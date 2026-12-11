// Schémas interactifs (canvas, sans bibliothèque).
// Règles : une seule couleur pour la donnée principale (--accent), le reste en encre et gris.
// Aucun mouvement ne tourne en boucle : chaque animation s'arrête seule (attention).
(function () {
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tok = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const T = () => ({ ink: tok('--text') || '#1f201d', muted: tok('--muted') || '#636361', line: tok('--border') || '#eaeaea', rule: tok('--rule') || '#f3f3f3', acc: tok('--accent') || '#1b6e66', accSoft: tok('--accent-soft') || '#dbeae8', surf: tok('--surface') || '#f6f6f4', ground: tok('--ground') || '#fff' });
  const FONT = '13px "Instrument Sans", system-ui, sans-serif';
  const fr = (x, d = 2) => Number(x).toLocaleString('fr-FR', { maximumFractionDigits: d, minimumFractionDigits: 0 });

  function canvas(cv, h) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2), w = cv.clientWidth || 320;
    cv.width = w * dpr; cv.height = h * dpr; cv.style.height = h + 'px';
    const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.font = FONT;
    return { g, w, h };
  }
  // Anime pendant `ms` puis s'arrête. Renvoie une fonction d'arrêt.
  function play(ms, frame, done) {
    if (reduce()) { frame(1); done && done(); return () => {}; }
    let id, t0 = performance.now(), alive = true;
    const step = (t) => { if (!alive) return; const p = Math.min(1, (t - t0) / ms); frame(p); if (p < 1) id = requestAnimationFrame(step); else done && done(); };
    id = requestAnimationFrame(step);
    return () => { alive = false; cancelAnimationFrame(id); };
  }
  const ease = (p) => 1 - Math.pow(1 - p, 3);
  const html = (s) => { const d = document.createElement('div'); d.innerHTML = s.trim(); return d.firstChild; };
  const seg = (items) => `<div class="seg" role="group">${items.map(([k, l], i) => `<button type="button" data-k="${k}" aria-pressed="${i === 0}">${l}</button>`).join('')}</div>`;
  function bindSeg(ui, on) {
    ui.querySelectorAll('.seg button').forEach((b) => b.addEventListener('click', () => { ui.querySelectorAll('.seg button').forEach((x) => x.setAttribute('aria-pressed', x === b)); on(b.dataset.k); }));
  }
  const slider = (cls, label, min, max, step, val, unit) => `<label class="sl"><span>${label} <output class="${cls}-o"></output>${unit ? ' ' + unit : ''}</span><input type="range" class="${cls}" min="${min}" max="${max}" step="${step}" value="${val}"></label>`;
  const readout = '<div class="readout" aria-live="polite"><p class="big"></p><p class="small"></p></div>';
  function axes(g, x0, y0, x1, y1, c) { g.strokeStyle = c.line; g.lineWidth = 1; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0, y1); g.lineTo(x1, y1); g.stroke(); }
  function onResize(cv, h, draw) { const ro = new ResizeObserver(() => { Object.assign(cv._s, canvas(cv, h)); draw(); }); ro.observe(cv); return () => ro.disconnect(); }

  // ---------- Mailles cristallines ----------
  function crystal(root) {
    const ui = html(`<div class="viz">${seg([['cc', 'Cubique centré'], ['cfc', 'Faces centrées'], ['hc', 'Hexagonal']])}
      <canvas aria-label="Maille en 3D. Glisse pour la tourner, ou utilise les flèches."></canvas>
      <dl class="facts"></dl><p class="hint">Glisse sur la maille, ou utilise les flèches du clavier, pour la tourner.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'); cv.tabIndex = 0; cv._s = canvas(cv, 260);
    const D = { cc: { n: 2, z: 8, c: '0,68', ex: 'Fe α, Cr, W' }, cfc: { n: 4, z: 12, c: '0,74', ex: 'Cu, Al, Ni, Fe γ' }, hc: { n: 6, z: 12, c: '0,74', ex: 'Zn, Mg, Co, Ti' } };
    const corners = []; for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) corners.push([x, y, z, 0]);
    D.cc.p = [...corners, [0, 0, 0, 1]];
    D.cfc.p = [...corners, [1, 0, 0, 1], [-1, 0, 0, 1], [0, 1, 0, 1], [0, -1, 0, 1], [0, 0, 1, 1], [0, 0, -1, 1]];
    const hex = []; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; hex.push([Math.cos(a), Math.sin(a)]); }
    D.hc.p = []; for (const z of [-1.1, 1.1]) { for (const [x, y] of hex) D.hc.p.push([x, z, y, 0]); D.hc.p.push([0, z, 0, 0]); }
    for (let i = 0; i < 3; i++) { const a = i * 2 * Math.PI / 3 + Math.PI / 6; D.hc.p.push([0.577 * Math.cos(a), 0, 0.577 * Math.sin(a), 1]); }
    const ec = []; for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) { const a = corners[i], b = corners[j]; if (Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 2) ec.push([a, b]); }
    const eh = []; for (const z of [-1.1, 1.1]) for (let i = 0; i < 6; i++) eh.push([[hex[i][0], z, hex[i][1]], [hex[(i + 1) % 6][0], z, hex[(i + 1) % 6][1]]]);
    for (let i = 0; i < 6; i++) eh.push([[hex[i][0], -1.1, hex[i][1]], [hex[i][0], 1.1, hex[i][1]]]);
    let k = 'cc', ry = 0.6, rx = -0.35, drag = null, stop = () => {};
    const proj = (p) => { const S = cv._s; let [x, y, z] = p; const cy = Math.cos(ry), sy = Math.sin(ry), cx = Math.cos(rx), sx = Math.sin(rx);[x, z] = [x * cy - z * sy, x * sy + z * cy];[y, z] = [y * cx - z * sx, y * sx + z * cx]; const s = Math.min(S.w, S.h) * 0.28, f = 4 / (4 + z); return [S.w / 2 + x * s * f, S.h / 2 + y * s * f, z, f]; };
    function draw() {
      const { g, w, h } = cv._s, c = T(); g.clearRect(0, 0, w, h);
      g.strokeStyle = c.line; g.lineWidth = 1.5;
      for (const [a, b] of (k === 'hc' ? eh : ec)) { const p = proj(a), q = proj(b); g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); }
      const pts = D[k].p.map((p) => [proj(p), p[3]]).sort((a, b) => b[0][2] - a[0][2]);
      const base = Math.min(w, h) * (k === 'cc' ? 0.075 : 0.065);
      for (const [[x, y, , f], t] of pts) {
        const r = base * f, gr = g.createRadialGradient(x - r / 3, y - r / 3, r / 6, x, y, r);
        gr.addColorStop(0, t ? '#e7f2f0' : '#ffffff'); gr.addColorStop(1, t ? c.acc : '#9a9a96');
        g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
      }
    }
    const facts = () => { const d = D[k]; ui.querySelector('.facts').innerHTML = `<div><dt>Atomes par maille</dt><dd>${d.n}</dd></div><div><dt>Voisins</dt><dd>${d.z}</dd></div><div><dt>Compacité</dt><dd>${d.c}</dd></div><div><dt>Exemples</dt><dd>${d.ex}</dd></div>`; };
    const spin = () => { stop(); const r0 = ry; stop = play(2600, (p) => { ry = r0 + ease(p) * Math.PI * 0.9; draw(); }); };
    bindSeg(ui, (v) => { k = v; facts(); spin(); });
    cv.addEventListener('pointerdown', (e) => { stop(); drag = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', (e) => { if (!drag) return; ry += (e.clientX - drag[0]) * 0.01; rx += (e.clientY - drag[1]) * 0.01; drag = [e.clientX, e.clientY]; draw(); });
    cv.addEventListener('pointerup', () => drag = null);
    cv.addEventListener('keydown', (e) => { const m = { ArrowLeft: [0, -0.2], ArrowRight: [0, 0.2], ArrowUp: [-0.2, 0], ArrowDown: [0.2, 0] }[e.key]; if (m) { e.preventDefault(); stop(); rx += m[0]; ry += m[1]; draw(); } });
    facts(); spin();
    const un = onResize(cv, 260, draw);
    return () => { stop(); un(); };
  }

  // ---------- Diagramme Fe-C simplifié ----------
  const FeC = {
    liq: (c) => c <= 4.3 ? 1538 - (1538 - 1147) * c / 4.3 : 1147 + (1252 - 1147) * (c - 4.3) / (6.67 - 4.3),
    sol: (c) => c <= 2.11 ? 1538 - (1538 - 1147) * c / 2.11 : 1147,
    a3: (c) => 912 - (912 - 727) * c / 0.77,
    acm: (c) => 727 + (1147 - 727) * (c - 0.77) / (2.11 - 0.77),
    a2: (T) => 0.022 * (912 - T) / (912 - 727),
    region(c, T) {
      if (T >= this.liq(c)) return { n: 'Liquide', d: 'Tout est fondu.' };
      if (T >= 1147 && (T >= this.sol(c) || c > 2.11)) return c > 4.3 ? { n: 'Liquide + cémentite', d: 'Des cristaux de Fe₃C se forment dans le liquide.' } : { n: 'Liquide + austénite', d: 'L’austénite cristallise dans le liquide.' };
      if (T >= 727) {
        if (c > 2.11) return { n: 'Austénite + cémentite', d: 'Fonte : présence de lédéburite.' };
        if (c > 0.77) return T >= this.acm(c) ? { n: 'Austénite γ', d: 'Fer CFC : tout le carbone est dissous.' } : { n: 'Austénite + cémentite', d: 'La cémentite se forme aux joints de grains.' };
        if (T >= this.a3(c)) return { n: 'Austénite γ', d: 'Fer CFC : tout le carbone est dissous.' };
        if (c <= this.a2(T)) return { n: 'Ferrite α', d: 'Fer CC presque pur.' };
        return { n: 'Ferrite + austénite', d: 'La ferrite proeutectoïde apparaît.' };
      }
      if (c <= 0.022 * T / 727) return { n: 'Ferrite α', d: 'Fer CC presque pur.' };
      let d;
      if (Math.abs(c - 0.77) < 0.015) d = 'Acier eutectoïde : 100 % perlite.';
      else if (c < 0.77) { const p = Math.round((c - 0.022) / (0.77 - 0.022) * 100); d = `Acier hypoeutectoïde : ≈ ${p} % perlite, ${100 - p} % ferrite proeutectoïde.`; }
      else if (c <= 2.11) { const p = Math.round((6.67 - c) / (6.67 - 0.77) * 100); d = `Acier hypereutectoïde : ≈ ${p} % perlite, ${100 - p} % cémentite proeutectoïde.`; }
      else d = 'Fonte blanche : perlite, cémentite et lédéburite transformée.';
      const fa = Math.round((6.67 - c) / (6.67 - 0.022) * 100);
      return { n: 'Ferrite + cémentite', d: `${d} Phases : ≈ ${fa} % ferrite, ${100 - fa} % cémentite (règle des leviers).` };
    }
  };
  function fec(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Diagramme fer-carbone simplifié. Touche pour placer le point."></canvas>${readout}
      ${slider('rc', 'Carbone', 0, 6.67, 0.01, 0.4, '%')}${slider('rt', 'Température', 400, 1600, 1, 700, '°C')}
      <button type="button" class="btn-quiet cool">Refroidir lentement</button><p class="hint">Diagramme simplifié : lignes droites, zone δ omise.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'), rc = ui.querySelector('.rc'), rt = ui.querySelector('.rt'); cv._s = canvas(cv, 300);
    const pad = { l: 40, r: 14, t: 10, b: 24 };
    const X = (c) => pad.l + (cv._s.w - pad.l - pad.r) * c / 6.67, Y = (t) => pad.t + (cv._s.h - pad.t - pad.b) * (1600 - t) / 1200;
    const line = (g, pts) => { g.beginPath(); pts.forEach(([a, b], i) => i ? g.lineTo(X(a), Y(b)) : g.moveTo(X(a), Y(b))); g.stroke(); };
    const fill = (g, f, pts) => { g.fillStyle = f; g.beginPath(); pts.forEach(([a, b], i) => i ? g.lineTo(X(a), Y(b)) : g.moveTo(X(a), Y(b))); g.closePath(); g.fill(); };
    function draw() {
      const { g, w, h } = cv._s, c = T(), C = +rc.value, t = +rt.value; g.clearRect(0, 0, w, h);
      fill(g, c.surf, [[0, 1600], [6.67, 1600], [6.67, 1252], [4.3, 1147], [0, 1538]]);
      fill(g, c.accSoft, [[0, 1538], [2.11, 1147], [0.77, 727], [0, 912]]);
      g.strokeStyle = c.muted; g.lineWidth = 1.4;
      line(g, [[0, 1538], [4.3, 1147], [6.67, 1252]]); line(g, [[0, 1538], [2.11, 1147], [6.67, 1147]]);
      line(g, [[0, 912], [0.77, 727], [2.11, 1147]]); line(g, [[0, 727], [6.67, 727]]);
      g.setLineDash([3, 4]); line(g, [[2.11, 400], [2.11, 1147]]); line(g, [[0.77, 400], [0.77, 727]]); g.setLineDash([]);
      g.fillStyle = c.muted; g.font = FONT;
      for (const v of [727, 912, 1147, 1538]) g.fillText(v, 2, Y(v) + 4);
      for (const v of [0, 0.77, 2.11, 4.3, 6.67]) { const s = fr(v); g.fillText(s, Math.min(X(v) - 8, w - g.measureText(s).width - 2), h - 6); }
      g.fillStyle = c.ink; g.font = '500 14px "Instrument Sans", system-ui';
      g.fillText('Liquide', X(3.2), Y(1460)); g.fillText('γ', X(0.55), Y(1020)); g.fillText('α + Fe₃C', X(3), Y(560)); g.fillText('γ + Fe₃C', X(3.2), Y(960));
      g.fillStyle = c.acc; g.strokeStyle = c.ground; g.lineWidth = 3; g.beginPath(); g.arc(X(C), Y(t), 8, 0, 7); g.fill(); g.stroke();
      const r = FeC.region(C, t); ui.querySelector('.big').textContent = r.n; ui.querySelector('.small').textContent = r.d;
      ui.querySelector('.rc-o').textContent = fr(C); ui.querySelector('.rt-o').textContent = t;
    }
    rc.oninput = rt.oninput = draw;
    const place = (e) => { const b = cv.getBoundingClientRect(); rc.value = Math.max(0, Math.min(6.67, (e.clientX - b.left - pad.l) / (b.width - pad.l - pad.r) * 6.67)); rt.value = Math.round(Math.max(400, Math.min(1600, 1600 - (e.clientY - b.top - pad.t) / (cv._s.h - pad.t - pad.b) * 1200))); draw(); };
    let down = false, stop = () => {};
    cv.addEventListener('pointerdown', (e) => { down = true; cv.setPointerCapture(e.pointerId); place(e); });
    cv.addEventListener('pointermove', (e) => down && place(e)); cv.addEventListener('pointerup', () => down = false);
    const btn = ui.querySelector('.cool');
    btn.onclick = () => { stop(); btn.disabled = true; stop = play(7000, (p) => { rt.value = Math.round(1600 - 1200 * p); draw(); }, () => { btn.disabled = false; }); };
    draw(); const un = onResize(cv, 300, draw);
    return () => { stop(); un(); };
  }

  // ---------- Essai de traction ----------
  function traction(root) {
    const M = { acier: { n: 'Acier doux S235', E: 210000, Re: 250, Rm: 400, A: 25 }, cuivre: { n: 'Cuivre recuit', E: 120000, Re: 70, Rm: 220, A: 45 }, alu: { n: 'Aluminium 6061-T6', E: 69000, Re: 275, Rm: 310, A: 12 } };
    const ui = html(`<div class="viz">${seg([['acier', 'Acier'], ['cuivre', 'Cuivre'], ['alu', 'Aluminium']])}<canvas aria-label="Courbe contrainte-déformation"></canvas>${readout}<button type="button" class="btn-quiet go">Lancer l’essai</button><p class="hint">Valeurs typiques de manuel, pour comparer.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 260);
    let k = 'acier', p = 1, stop = () => {};
    const sig = (m, e) => { const ee = m.Re / m.E * 100, eu = m.A * 0.72; if (e <= ee) return e / 100 * m.E; if (e <= eu) return m.Re + (m.Rm - m.Re) * Math.sin((e - ee) / (eu - ee) * Math.PI / 2); const u = (e - eu) / (m.A - eu); return m.Rm - m.Rm * 0.22 * u * u; };
    function draw() {
      const { g, w, h } = cv._s, c = T(), m = M[k]; g.clearRect(0, 0, w, h);
      const pl = 40, W = w * 0.66 - pl, H = h - 34, X = (e) => pl + W * e / 50, Y = (s) => 10 + H * (1 - s / 450);
      axes(g, pl, 10, pl + W, 10 + H, c); g.fillStyle = c.muted; g.font = FONT;
      g.fillText('σ (MPa)', 2, 12); g.fillText('ε (%)', pl + W - 30, h - 6); for (const s of [100, 200, 300, 400]) g.fillText(s, 8, Y(s) + 4);
      for (const o of Object.keys(M)) { if (o === k) continue; g.strokeStyle = c.line; g.lineWidth = 1.5; g.beginPath(); for (let e = 0; e <= M[o].A; e += M[o].A / 200) { const s = sig(M[o], e); e ? g.lineTo(X(e), Y(s)) : g.moveTo(X(e), Y(s)); } g.stroke(); }
      const en = p * m.A; g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath();
      for (let e = 0; e <= en; e += m.A / 300) { const s = sig(m, e); e ? g.lineTo(X(e), Y(s)) : g.moveTo(X(e), Y(s)); } g.stroke();
      g.fillStyle = c.acc; g.beginPath(); g.arc(X(en), Y(sig(m, en)), 4, 0, 7); g.fill();
      if (p > 0.1) { g.setLineDash([3, 4]); g.strokeStyle = c.muted; g.lineWidth = 1; g.beginPath(); g.moveTo(pl, Y(m.Re)); g.lineTo(X(m.A), Y(m.Re)); g.stroke(); g.setLineDash([]); g.fillStyle = c.muted; g.fillText('Re', X(m.A) + 4, Y(m.Re) + 4); }
      const cx = w * 0.84, L0 = H * 0.55, L = L0 * (1 + en / 100), top = 10 + (H - L) / 2, nk = p > 0.72 ? (p - 0.72) / 0.28 : 0, wd = 16 * (1 - en / 300);
      g.fillStyle = c.muted; g.fillRect(cx - 18, top - 14, 36, 14); g.fillRect(cx - 18, top + L, 36, 14); g.fillStyle = '#b9bcbd';
      if (p >= 1) { g.fillRect(cx - wd / 2, top, wd, L / 2 - 4); g.fillRect(cx - wd / 2, top + L / 2 + 4, wd, L / 2 - 4); }
      else { g.beginPath(); g.moveTo(cx - wd / 2, top); g.lineTo(cx - wd / 2 + nk * wd * 0.32, top + L / 2); g.lineTo(cx - wd / 2, top + L); g.lineTo(cx + wd / 2, top + L); g.lineTo(cx + wd / 2 - nk * wd * 0.32, top + L / 2); g.lineTo(cx + wd / 2, top); g.closePath(); g.fill(); }
      const ph = p >= 1 ? 'rupture' : en <= m.Re / m.E * 105 ? 'domaine élastique' : p < 0.72 ? 'déformation plastique' : 'striction';
      ui.querySelector('.big').textContent = `${m.n} : ${ph}`;
      ui.querySelector('.small').textContent = `E = ${m.E / 1000} GPa · Re = ${m.Re} MPa · Rm = ${m.Rm} MPa · A = ${m.A} %`;
    }
    const run = () => { stop(); stop = play(5000, (q) => { p = q; draw(); }); };
    bindSeg(ui, (v) => { k = v; run(); }); ui.querySelector('.go').onclick = run;
    draw(); const un = onResize(cv, 260, draw);
    return () => { stop(); un(); };
  }

  // ---------- Diagramme P-V ----------
  function pv(root) {
    const ui = html(`<div class="viz">${seg([['iso', 'Isotherme'], ['adia', 'Adiabatique'], ['isob', 'Isobare']])}<canvas aria-label="Détente d’un gaz parfait sur un diagramme P-V"></canvas>${readout}<button type="button" class="btn-quiet go">Rejouer la détente</button><p class="hint">1 mol d’air (γ = 1,4), de 1 L à 3 L, départ à 300 K. Travail fourni = aire colorée.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 250);
    const R = 8.314, T1 = 300, V1 = 1e-3, V2 = 3e-3, P1 = R * T1 / V1, gm = 1.4; let k = 'iso', t = 1, stop = () => {};
    const P = (V) => k === 'iso' ? P1 * V1 / V : k === 'adia' ? P1 * Math.pow(V1 / V, gm) : P1;
    const Wk = (V) => k === 'iso' ? R * T1 * Math.log(V / V1) : k === 'adia' ? (P1 * V1 - P(V) * V) / (gm - 1) : P1 * (V - V1);
    function draw() {
      const { g, w, h } = cv._s, c = T(); g.clearRect(0, 0, w, h);
      const pl = 44, W = w * 0.68 - pl, H = h - 34, X = (V) => pl + W * (V - 0.5e-3) / 3e-3, Y = (p) => 10 + H * (1 - p / (P1 * 1.1)), Vn = V1 + (V2 - V1) * t;
      g.fillStyle = c.accSoft; g.beginPath(); g.moveTo(X(V1), Y(0)); for (let V = V1; V <= Vn; V += 2e-5) g.lineTo(X(V), Y(P(V))); g.lineTo(X(Vn), Y(0)); g.closePath(); g.fill();
      axes(g, pl, 10, pl + W, 10 + H, c);
      g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath(); for (let V = V1; V <= V2; V += 2e-5) V === V1 ? g.moveTo(X(V), Y(P(V))) : g.lineTo(X(V), Y(P(V))); g.stroke();
      g.fillStyle = c.ink; g.beginPath(); g.arc(X(Vn), Y(P(Vn)), 4.5, 0, 7); g.fill();
      g.fillStyle = c.muted; g.font = FONT; g.fillText('P (bar)', 2, 12); g.fillText('V (L)', pl + W - 26, h - 6);
      for (const b of [5, 10, 20]) g.fillText(b, 16, Y(b * 1e5) + 4); for (const v of [1, 2, 3]) g.fillText(v, X(v * 1e-3) - 3, h - 18);
      const cx = w * 0.85, cw = 44, base = 10 + H, hp = H * (Vn / 3.4e-3);
      g.strokeStyle = c.muted; g.lineWidth = 1.5; g.strokeRect(cx - cw / 2, 10, cw, H);
      g.fillStyle = c.accSoft; g.fillRect(cx - cw / 2 + 2, base - hp, cw - 4, hp); g.fillStyle = c.muted; g.fillRect(cx - cw / 2 + 2, base - hp - 7, cw - 4, 7);
      ui.querySelector('.big').textContent = `Travail fourni : ${fr(Math.round(Wk(Vn)), 0)} J`;
      ui.querySelector('.small').textContent = `V = ${fr(Vn * 1000)} L · P = ${fr(P(Vn) / 1e5, 1)} bar · T = ${Math.round(P(Vn) * Vn / R)} K`;
    }
    const run = () => { stop(); stop = play(3500, (q) => { t = ease(q); draw(); }); };
    bindSeg(ui, (v) => { k = v; run(); }); ui.querySelector('.go').onclick = run;
    run(); const un = onResize(cv, 250, draw);
    return () => { stop(); un(); };
  }

  // ---------- Loi de Faraday ----------
  function faraday(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Cellule d’électrolyse"></canvas>${readout}${slider('ri', 'Courant', 1, 500, 1, 100, 'A')}${slider('rh', 'Durée', 1, 48, 1, 24, 'h')}${slider('re', 'Rendement de courant', 60, 100, 1, 90, '%')}</div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 170);
    const ri = ui.querySelector('.ri'), rh = ui.querySelector('.rh'), re = ui.querySelector('.re');
    const ions = Array.from({ length: 18 }, (_, i) => ({ x: (i * 0.37) % 1, y: (i * 0.61) % 1, s: 0.5 + ((i * 7) % 10) / 10 }));
    let stop = () => {}, layer = 0;
    function draw(a = 0) {
      const { g, w, h } = cv._s, c = T(); g.clearRect(0, 0, w, h);
      g.fillStyle = c.surf; g.fillRect(16, 24, w - 32, h - 32); g.strokeStyle = c.line; g.strokeRect(16, 24, w - 32, h - 32);
      g.fillStyle = c.muted; g.fillRect(44, 12, 12, h - 28); g.fillStyle = c.ink; g.fillRect(w - 56, 12, 12, h - 28);
      g.fillStyle = c.acc; g.fillRect(w - 56 - layer, 30, layer, h - 46);
      g.fillStyle = c.muted; g.font = FONT; g.fillText('Anode +', 30, 10); g.fillText('Cathode −', w - 96, 10);
      for (const o of ions) { const x = 66 + (w - 136) * ((o.x + a * o.s) % 1), y = 34 + (h - 56) * o.y; g.fillStyle = c.acc; g.globalAlpha = 0.8; g.beginPath(); g.arc(x, y, 4.5, 0, 7); g.fill(); g.globalAlpha = 1; }
    }
    function calc() {
      const I = +ri.value, H = +rh.value, e = +re.value / 100, m = 63.55 * I * H * 3600 / (2 * 96485);
      ui.querySelector('.ri-o').textContent = I; ui.querySelector('.rh-o').textContent = H; ui.querySelector('.re-o').textContent = re.value;
      ui.querySelector('.big').textContent = `Cuivre déposé : ${fr(m * e / 1000)} kg`;
      ui.querySelector('.small').textContent = `Théorique ${fr(m / 1000)} kg = 63,55 × ${I} A × ${fr(H * 3600, 0)} s / (2 × 96 485)`;
      layer = Math.min(10, 2 + (m * e) / 3000);
      stop(); stop = play(1800, (p) => draw(p * 0.8));
    }
    ri.oninput = rh.oninput = re.oninput = calc; calc();
    const un = onResize(cv, 170, () => draw());
    return () => { stop(); un(); };
  }

  // ---------- Titrage acide fort / base forte ----------
  function titrage(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Courbe de titrage de HCl par NaOH"></canvas>${readout}${slider('rv', 'NaOH versé', 0, 25, 0.1, 6, 'mL')}<p class="hint">10,0 mL de HCl à 0,125 mol/L dosés par NaOH à 0,100 mol/L.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 250); const rv = ui.querySelector('.rv');
    const Ca = 0.125, Va = 10, Cb = 0.1, Ve = Ca * Va / Cb;
    const pH = (v) => { const na = Ca * Va, nb = Cb * v, V = Va + v; if (Math.abs(na - nb) < 1e-9) return 7; if (na > nb) return -Math.log10((na - nb) / V); return 14 + Math.log10((nb - na) / V); };
    function draw() {
      const { g, w, h } = cv._s, c = T(), v = +rv.value; g.clearRect(0, 0, w, h);
      const pl = 34, W = w - pl - 12, H = h - 32, X = (x) => pl + W * x / 25, Y = (p) => 8 + H * (1 - p / 14);
      axes(g, pl, 8, pl + W, 8 + H, c); g.fillStyle = c.muted; g.font = FONT;
      for (const p of [1, 7, 13]) g.fillText(p, 10, Y(p) + 4); g.fillText('pH', 4, 14); g.fillText('V (mL)', pl + W - 44, h - 4);
      g.setLineDash([3, 4]); g.strokeStyle = c.line; g.beginPath(); g.moveTo(X(Ve), 8); g.lineTo(X(Ve), 8 + H); g.stroke(); g.setLineDash([]);
      g.fillText('équivalence', X(Ve) + 4, 20);
      g.strokeStyle = c.line; g.lineWidth = 1.5; g.beginPath(); for (let x = 0; x <= 25; x += 0.02) { x ? g.lineTo(X(x), Y(pH(x))) : g.moveTo(X(x), Y(pH(x))); } g.stroke();
      g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath(); for (let x = 0; x <= v; x += 0.02) { x ? g.lineTo(X(x), Y(pH(x))) : g.moveTo(X(x), Y(pH(x))); } g.stroke();
      g.fillStyle = c.acc; g.beginPath(); g.arc(X(v), Y(pH(v)), 5, 0, 7); g.fill();
      ui.querySelector('.rv-o').textContent = fr(v, 1);
      const p = pH(v), near = Math.abs(v - Ve) < 0.3;
      ui.querySelector('.big').textContent = `pH = ${fr(p, 2)}`;
      ui.querySelector('.small').textContent = near ? 'Tu es au saut de pH : c’est l’équivalence (12,5 mL).' : v < Ve ? `Il reste de l’acide : ${fr((Ca * Va - Cb * v), 2)} mmol de H₃O⁺.` : `La base est en excès : ${fr(Cb * v - Ca * Va, 2)} mmol de OH⁻.`;
    }
    rv.oninput = draw; draw(); return onResize(cv, 250, draw);
  }

  // ---------- Cinétique d'ordre 1 + Arrhenius ----------
  function cinetique(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Concentration en fonction du temps"></canvas>${readout}${slider('rT', 'Température', 15, 75, 1, 25, '°C')}<p class="hint">Ea = 50 kJ/mol, k = 0,02 min⁻¹ à 25 °C. Courbe grise : 25 °C.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 240); const rT = ui.querySelector('.rT');
    const Ea = 50000, R = 8.314, k25 = 0.02, kT = (t) => k25 * Math.exp(-Ea / R * (1 / (t + 273.15) - 1 / 298.15));
    function draw() {
      const { g, w, h } = cv._s, c = T(), t = +rT.value, k = kT(t); g.clearRect(0, 0, w, h);
      const pl = 40, W = w - pl - 12, H = h - 32, X = (m) => pl + W * m / 120, Y = (C) => 8 + H * (1 - C);
      axes(g, pl, 8, pl + W, 8 + H, c); g.fillStyle = c.muted; g.font = FONT; g.fillText('C / C₀', 2, 14); g.fillText('t (min)', pl + W - 40, h - 4);
      for (const m of [0, 60, 120]) g.fillText(m, X(m) - 6, h - 16); g.fillText('0,5', 14, Y(0.5) + 4);
      const curve = (kk, col, lw) => { g.strokeStyle = col; g.lineWidth = lw; g.beginPath(); for (let m = 0; m <= 120; m += 0.5) { const C = Math.exp(-kk * m); m ? g.lineTo(X(m), Y(C)) : g.moveTo(X(m), Y(C)); } g.stroke(); };
      curve(k25, c.line, 1.5); curve(k, c.acc, 2.5);
      const th = Math.log(2) / k; if (th <= 120) { g.setLineDash([3, 4]); g.strokeStyle = c.muted; g.lineWidth = 1; g.beginPath(); g.moveTo(pl, Y(0.5)); g.lineTo(X(th), Y(0.5)); g.lineTo(X(th), 8 + H); g.stroke(); g.setLineDash([]); }
      ui.querySelector('.rT-o').textContent = t;
      ui.querySelector('.big').textContent = `Demi-vie : ${fr(th, 1)} min`;
      ui.querySelector('.small').textContent = `k = ${fr(k, 4)} min⁻¹, soit ${fr(k / k25, 1)} fois plus vite qu’à 25 °C.`;
    }
    rT.oninput = draw; draw(); return onResize(cv, 240, draw);
  }

  // ---------- Rhéologie : courbes d'écoulement ----------
  function rheo(root) {
    const F = { newton: { n: 'Newtonien (eau, huile)', f: (g) => 0.08 * g }, fluid: { n: 'Rhéofluidifiant (n = 0,5)', f: (g) => 1.2 * Math.sqrt(g) }, bingham: { n: 'Bingham (pulpe épaisse)', f: (g) => 12 + 0.05 * g } };
    const ui = html(`<div class="viz">${seg([['bingham', 'Bingham'], ['newton', 'Newtonien'], ['fluid', 'Rhéofluidifiant']])}<canvas aria-label="Contrainte en fonction de la vitesse de cisaillement"></canvas>${readout}${slider('rg', 'Vitesse de cisaillement', 0, 300, 1, 200, 's⁻¹')}</div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 240); const rg = ui.querySelector('.rg'); let k = 'bingham';
    function draw() {
      const { g, w, h } = cv._s, c = T(), gd = +rg.value; g.clearRect(0, 0, w, h);
      const pl = 40, W = w - pl - 12, H = h - 32, X = (x) => pl + W * x / 300, Y = (s) => 8 + H * (1 - s / 32);
      axes(g, pl, 8, pl + W, 8 + H, c); g.fillStyle = c.muted; g.font = FONT; g.fillText('τ (Pa)', 2, 14); g.fillText('γ̇ (s⁻¹)', pl + W - 46, h - 4);
      for (const s of [10, 20, 30]) g.fillText(s, 16, Y(s) + 4);
      for (const [id, m] of Object.entries(F)) { g.strokeStyle = id === k ? c.acc : c.line; g.lineWidth = id === k ? 2.5 : 1.5; g.beginPath(); for (let x = 0; x <= 300; x += 2) { const s = m.f(x); x ? g.lineTo(X(x), Y(s)) : g.moveTo(X(x), Y(s)); } g.stroke(); }
      const s = F[k].f(gd); g.fillStyle = c.acc; g.beginPath(); g.arc(X(gd), Y(s), 5, 0, 7); g.fill();
      ui.querySelector('.rg-o').textContent = gd;
      ui.querySelector('.big').textContent = `${F[k].n} : τ = ${fr(s, 1)} Pa`;
      ui.querySelector('.small').textContent = gd ? `Viscosité apparente : ${fr(s / gd, 3)} Pa·s.` + (k === 'bingham' ? ' Sous 12 Pa, la pulpe ne coule pas.' : '') : k === 'bingham' ? 'Au repos, il faut dépasser 12 Pa pour que la pulpe coule.' : 'Au repos, aucune contrainte.';
    }
    bindSeg(ui, (v) => { k = v; draw(); }); rg.oninput = draw; draw(); return onResize(cv, 240, draw);
  }

  // ---------- Reynolds ----------
  function reynolds(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Écoulement dans un tuyau"></canvas>${readout}${slider('rvv', 'Vitesse', 0.005, 2, 0.005, 0.03, 'm/s')}${slider('rd', 'Diamètre', 1, 20, 1, 5, 'cm')}<p class="hint">Eau à 20 °C : ρ = 1000 kg/m³, μ = 0,001 Pa·s.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 150); const rv = ui.querySelector('.rvv'), rd = ui.querySelector('.rd'); let stop = () => {};
    function draw(a = 0) {
      const { g, w, h } = cv._s, c = T(), V = +rv.value, D = +rd.value / 100, Re = 1000 * V * D / 0.001; g.clearRect(0, 0, w, h);
      const top = 20, bot = h - 20; g.fillStyle = c.surf; g.fillRect(0, top, w, bot - top); g.strokeStyle = c.muted; g.lineWidth = 2; g.beginPath(); g.moveTo(0, top); g.lineTo(w, top); g.moveTo(0, bot); g.lineTo(w, bot); g.stroke();
      const turb = Math.max(0, Math.min(1, (Re - 2000) / 2000));
      for (let i = 1; i < 8; i++) {
        const y0 = top + (bot - top) * i / 8; g.strokeStyle = c.acc; g.globalAlpha = 0.7; g.lineWidth = 1.5; g.beginPath();
        for (let x = 0; x <= w; x += 4) { const y = y0 + turb * 7 * Math.sin(x / 13 + i * 1.7 + a * 9) * Math.sin(x / 37 + i + a * 4); x ? g.lineTo(x, y) : g.moveTo(x, y); }
        g.stroke(); g.globalAlpha = 1;
      }
      ui.querySelector('.rvv-o').textContent = fr(V, 3); ui.querySelector('.rd-o').textContent = rd.value;
      ui.querySelector('.big').textContent = `Re = ${fr(Math.round(Re), 0)} : ${Re < 2000 ? 'laminaire' : Re > 4000 ? 'turbulent' : 'transition'}`;
      ui.querySelector('.small').textContent = Re < 2000 ? 'Les couches glissent les unes sur les autres sans se mélanger.' : Re > 4000 ? 'Des tourbillons mélangent le fluide. Les pertes de charge augmentent.' : 'Zone instable entre 2000 et 4000.';
    }
    const upd = () => { stop(); stop = play(1600, (p) => draw(p)); };
    rv.oninput = rd.oninput = upd; draw(); const un = onResize(cv, 150, () => draw());
    return () => { stop(); un(); };
  }

  // ---------- Loi normale ----------
  function gauss(root) {
    const ui = html(`<div class="viz"><canvas aria-label="Courbe de la loi normale"></canvas>${readout}${slider('rk', 'Largeur de la zone', 0.5, 3, 0.5, 1, 'écart(s)-type')}${slider('rs', 'Écart-type σ', 0.05, 0.3, 0.01, 0.1, '% Cu')}<p class="hint">Teneur moyenne μ = 2,0 % Cu.</p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 230); const rk = ui.querySelector('.rk'), rs = ui.querySelector('.rs');
    const erf = (x) => { const s = Math.sign(x); x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x); const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return s * y; };
    function draw() {
      const { g, w, h } = cv._s, c = T(), k = +rk.value, s = +rs.value, mu = 2; g.clearRect(0, 0, w, h);
      const pl = 12, W = w - 24, H = h - 32, X = (x) => pl + W * (x - 1) / 2, f = (x) => Math.exp(-((x - mu) ** 2) / (2 * s * s)), Y = (v) => 8 + H * (1 - v * 0.95);
      g.fillStyle = c.accSoft; g.beginPath(); g.moveTo(X(mu - k * s), Y(0)); for (let x = mu - k * s; x <= mu + k * s; x += 0.002) g.lineTo(X(x), Y(f(x))); g.lineTo(X(mu + k * s), Y(0)); g.closePath(); g.fill();
      g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath(); for (let x = 1; x <= 3; x += 0.002) { x === 1 ? g.moveTo(X(x), Y(f(x))) : g.lineTo(X(x), Y(f(x))); } g.stroke();
      axes(g, pl, 8 + H, pl + W, 8 + H, c); g.fillStyle = c.muted; g.font = FONT;
      for (const x of [1.5, 2, 2.5]) g.fillText(fr(x, 1), X(x) - 8, h - 6);
      const pr = erf(k / Math.SQRT2) * 100; ui.querySelector('.rk-o').textContent = fr(k, 1); ui.querySelector('.rs-o').textContent = fr(s, 2);
      ui.querySelector('.big').textContent = `${fr(pr, 1)} % des analyses entre ${fr(mu - k * s, 2)} et ${fr(mu + k * s, 2)} % Cu`;
      ui.querySelector('.small').textContent = 'À 1, 2 et 3 écarts-types : 68, 95 et 99,7 %.';
    }
    rk.oninput = rs.oninput = draw; draw(); return onResize(cv, 230, draw);
  }


  // ---------- Cycles moteurs : Otto, Diesel, Brayton ----------
  // Cycles idéaux à l'air (γ = 1,4). Départ 1 bar, 15 °C. Otto et Diesel reçoivent 1 800 kJ/kg ;
  // Brayton chauffe jusqu'à 1 300 K. Mêmes hypothèses que les exercices 31 à 36 du recueil.
  function cycles(root) {
    const ui = html(`<div class="viz">${seg([['otto', 'Otto'], ['diesel', 'Diesel'], ['brayton', 'Brayton']])}<canvas aria-label="Cycle moteur sur un diagramme P-v"></canvas>${readout}${slider('rr', 'Taux de compression', 4, 14, 0.5, 8, '')}<p class="hint"></p></div>`);
    root.appendChild(ui); const cv = ui.querySelector('canvas'); cv._s = canvas(cv, 250);
    const g0 = 1.4, cvA = 0.718, cpA = 1.005, rA = 0.287, T1 = 288.15, p1 = 100, q = 1800, Tmax = 1300;
    const rr = ui.querySelector('.rr'), out = ui.querySelector('.rr-o'), hint = ui.querySelector('.hint');
    const RANGE = { otto: [4, 14, 8], diesel: [12, 24, 18], brayton: [2, 20, 7] };
    const HINT = { otto: 'Essence : chaleur reçue à volume constant (1 800 kJ/kg). Rendement = 1 − 1/r^(γ−1).', diesel: 'Diesel : chaleur reçue à pression constante (1 800 kJ/kg). À même r, moins bon qu’Otto, mais il supporte des r bien plus grands.', brayton: 'Turbine à gaz : compression, chauffe à pression constante jusqu’à 1 300 K, détente. Ici le réglage est le rapport des pressions.' };
    let k = 'otto', t = 1, stop = () => {};
    // Renvoie les 4 états {p (kPa), v (m³/kg), T (K)} et le rendement.
    function states() {
      const r = +rr.value, v1 = rA * T1 / p1, s1 = { p: p1, v: v1, T: T1 };
      if (k === 'brayton') {
        const p2 = p1 * r, T2 = T1 * Math.pow(r, (g0 - 1) / g0), T3 = Math.max(Tmax, T2 + 50), T4 = T3 / Math.pow(r, (g0 - 1) / g0);
        return { S: [s1, { p: p2, v: rA * T2 / p2, T: T2 }, { p: p2, v: rA * T3 / p2, T: T3 }, { p: p1, v: rA * T4 / p1, T: T4 }], eta: 1 - (T4 - T1) / (T3 - T2) };
      }
      const v2 = v1 / r, T2 = T1 * Math.pow(r, g0 - 1), s2 = { p: rA * T2 / v2, v: v2, T: T2 };
      if (k === 'otto') {
        const T3 = T2 + q / cvA, T4 = T3 / Math.pow(r, g0 - 1);
        return { S: [s1, s2, { p: rA * T3 / v2, v: v2, T: T3 }, { p: rA * T4 / v1, v: v1, T: T4 }], eta: 1 - (T4 - T1) / (T3 - T2) };
      }
      const T3 = T2 + q / cpA, v3 = v2 * T3 / T2, T4 = T3 * Math.pow(v3 / v1, g0 - 1);
      return { S: [s1, s2, { p: s2.p, v: v3, T: T3 }, { p: rA * T4 / v1, v: v1, T: T4 }], eta: 1 - (T4 - T1) / (g0 * (T3 - T2)) };
    }
    // Points d'un côté du cycle : isentropique (p·v^γ = cte), isochore ou isobare.
    function side(a, b, kind) {
      const pts = [];
      for (let i = 0; i <= 40; i++) {
        const f = i / 40, v = a.v + (b.v - a.v) * f;
        pts.push(kind === 's' ? { v, p: a.p * Math.pow(a.v / v, g0) } : kind === 'v' ? { v: a.v, p: a.p + (b.p - a.p) * f } : { v, p: a.p });
      }
      return pts;
    }
    function draw() {
      const { g, w, h } = cv._s, c = T(), { S, eta } = states(); g.clearRect(0, 0, w, h);
      const kinds = k === 'otto' ? ['s', 'v', 's', 'v'] : k === 'diesel' ? ['s', 'p', 's', 'v'] : ['s', 'p', 's', 'p'];
      const path = kinds.flatMap((kd, i) => side(S[i], S[(i + 1) % 4], kd));
      const vmax = Math.max(...S.map((s) => s.v)) * 1.08, pmax = Math.max(...S.map((s) => s.p)) * 1.1;
      const pl = 44, W = w - pl - 16, H = h - 34, X = (v) => pl + W * v / vmax, Y = (p) => 10 + H * (1 - p / pmax);
      g.fillStyle = c.accSoft; g.beginPath(); path.forEach((pt, i) => i ? g.lineTo(X(pt.v), Y(pt.p)) : g.moveTo(X(pt.v), Y(pt.p))); g.closePath(); g.fill();
      axes(g, pl, 10, pl + W, 10 + H, c);
      const n = Math.max(2, Math.round(path.length * t));
      g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath(); path.slice(0, n).forEach((pt, i) => i ? g.lineTo(X(pt.v), Y(pt.p)) : g.moveTo(X(pt.v), Y(pt.p))); g.stroke();
      g.fillStyle = c.ink; g.font = FONT; S.forEach((s, i) => { g.beginPath(); g.arc(X(s.v), Y(s.p), 3.5, 0, 7); g.fill(); g.fillText(String(i + 1), X(s.v) + 6, Y(s.p) - 6); });
      g.fillStyle = c.muted; g.fillText('P', 18, 14); g.fillText('v', pl + W - 8, h - 8);
      ui.querySelector('.big').textContent = `Rendement : ${fr(100 * eta, 1)} %`;
      ui.querySelector('.small').textContent = `T max ${fr(Math.max(...S.map((s) => s.T)) - 273.15, 0)} °C · P max ${fr(Math.max(...S.map((s) => s.p)) / 100, 1)} bar · sortie ${fr(S[3].T - 273.15, 0)} °C`;
      out.textContent = fr(+rr.value, 1);
    }
    function setKind(v) {
      k = v; const [a, b, d] = RANGE[k]; rr.min = a; rr.max = b; rr.value = d;
      ui.querySelector('.sl span').firstChild.textContent = k === 'brayton' ? 'Rapport des pressions ' : 'Taux de compression ';
      hint.textContent = HINT[k]; run();
    }
    const run = () => { stop(); stop = play(2500, (p) => { t = ease(p); draw(); }); };
    bindSeg(ui, setKind); rr.addEventListener('input', () => { t = 1; draw(); });
    setKind('otto'); const un = onResize(cv, 250, draw);
    return () => { stop(); un(); };
  }

  // ---------- Transformations d'un gaz parfait : diagrammes P-v et T-s côte à côte ----------
  // 1 kg d'air, état 1 : 1 bar, 300 K. Convention : W > 0 quand le gaz reçoit du travail (W = −∫p dv).
  function transfo(root) {
    const KINDS = [['v', 'Isochore'], ['p', 'Isobare'], ['T', 'Isotherme'], ['s', 'Adiabatique'], ['n', 'Polytropique']];
    const ui = html(`<div class="viz">${seg(KINDS)}<div class="seg dir" role="group"><button type="button" data-d="1" aria-pressed="true">Compression ou chauffage</button><button type="button" data-d="-1" aria-pressed="false">Détente ou refroidissement</button></div>
      <div class="twin"><figure><canvas aria-label="Diagramme pression-volume : l’aire sous la courbe vaut le travail"></canvas><figcaption>Diagramme (p, v) : l’aire sous la courbe est le travail.</figcaption></figure><figure><canvas aria-label="Diagramme température-entropie : l’aire sous la courbe vaut la chaleur"></canvas><figcaption>Diagramme (T, s) : l’aire sous la courbe est la chaleur.</figcaption></figure></div>
      ${readout}<table class="tbil"><tbody></tbody></table>${slider('kr', 'Rapport', 1.2, 5, 0.1, 3, '')}<label class="sl nn" hidden><span>Exposant n <output class="nn-o"></output></span><input type="range" class="nni" min="1.05" max="1.6" step="0.01" value="1.3"></label><p class="hint"></p></div>`);
    root.appendChild(ui);
    const [cvP, cvS] = ui.querySelectorAll('canvas'); cvP._s = canvas(cvP, 220); cvS._s = canvas(cvS, 220);
    const r = 0.287, cv0 = 0.718, cp = 1.005, g0 = cp / cv0, p1 = 100, T1 = 300, v1 = r * T1 / p1;
    const kr = ui.querySelector('.kr'), nn = ui.querySelector('.nni');
    let k = 'v', dir = 1, t = 1, stop = () => {};
    const HINT = {
      v: 'Volume constant : le gaz ne travaille pas (W = 0). Toute la chaleur reçue augmente son énergie interne : Q = cv·ΔT. Le rapport est T₂/T₁.',
      p: 'Pression constante : Q = cp·ΔT = ΔH et W = −p·(v₂ − v₁). Sur le diagramme (T, s), l’isobare monte moins vite que l’isochore (pente T/cp contre T/cv). Le rapport est v₂/v₁.',
      T: 'Température constante : ΔU = 0, donc Q = −W. W = r·T·ln(p₂/p₁). Sur le diagramme (T, s), c’est une droite horizontale. Le rapport est p₂/p₁.',
      s: 'Adiabatique réversible (isentropique) : Q = 0, p·v^γ = constante. Tout le travail reçu chauffe le gaz : W = cv·ΔT. Sur le diagramme (T, s), c’est une droite verticale. Le rapport est p₂/p₁.',
      n: 'Polytropique : p·vⁿ = constante. W = r·(T₂ − T₁)/(n − 1), Q = ΔU − W. Entre l’isotherme (n = 1) et l’isentropique (n = γ = 1,4), le gaz cède de la chaleur pendant une compression. Le rapport est p₂/p₁.'
    };
    // État au paramètre f (0 → 1) le long de la transformation.
    function at(f) {
      const K = Math.pow(+kr.value, dir), n = k === 'T' ? 1 : k === 's' ? g0 : +nn.value;
      let p, v, T;
      if (k === 'v') { v = v1; T = T1 * (1 + (K - 1) * f); p = r * T / v; }
      else if (k === 'p') { p = p1; v = v1 * (1 + (K - 1) * f); T = p * v / r; }
      else { p = p1 * (1 + (K - 1) * f); v = v1 * Math.pow(p1 / p, 1 / n); T = p * v / r; }
      return { p, v, T, s: cv0 * Math.log(T / T1) + r * Math.log(v / v1) };
    }
    function bilan() {
      const a = at(0), b = at(1), n = k === 'T' ? 1 : k === 's' ? g0 : +nn.value, dT = b.T - a.T;
      const dU = cv0 * dT, dH = cp * dT, dS = b.s;
      let W;
      if (k === 'v') W = 0; else if (k === 'p') W = -p1 * (b.v - a.v); else if (k === 'T') W = r * T1 * Math.log(b.p / a.p); else W = r * dT / (n - 1);
      return { a, b, W, Q: dU - W, dU, dH, dS };
    }
    function plot(cvx, pts, X, Y, xl, yl, x0, x1, y0, y1, fillBase) {
      const { g, w, h } = cvx._s, c = T(); g.clearRect(0, 0, w, h);
      const pl = 40, W = w - pl - 14, H = h - 30, px = (x) => pl + W * (x - x0) / (x1 - x0), py = (y) => 8 + H * (1 - (y - y0) / (y1 - y0));
      const n = Math.max(2, Math.round(pts.length * t)), vis = pts.slice(0, n);
      g.fillStyle = c.accSoft; g.beginPath(); g.moveTo(px(X(vis[0])), py(fillBase));
      vis.forEach((q) => g.lineTo(px(X(q)), py(Y(q)))); g.lineTo(px(X(vis[vis.length - 1])), py(fillBase)); g.closePath(); g.fill();
      axes(g, pl, 8, pl + W, 8 + H, c);
      g.strokeStyle = c.acc; g.lineWidth = 2.5; g.beginPath(); vis.forEach((q, i) => i ? g.lineTo(px(X(q)), py(Y(q))) : g.moveTo(px(X(q)), py(Y(q)))); g.stroke();
      g.fillStyle = c.ink; [[pts[0], '1'], [vis[vis.length - 1], vis.length === pts.length ? '2' : '']].forEach(([q, l]) => { g.beginPath(); g.arc(px(X(q)), py(Y(q)), 3.5, 0, 7); g.fill(); if (l) g.fillText(l, px(X(q)) + 6, py(Y(q)) - 6); });
      g.fillStyle = c.muted; g.fillText(yl, 6, 16); g.fillText(xl, pl + W - 14, h - 6);
    }
    function draw() {
      const pts = Array.from({ length: 61 }, (_, i) => at(i / 60)), B = bilan();
      const vmax = Math.max(...pts.map((q) => q.v)) * 1.1, pmax = Math.max(...pts.map((q) => q.p)) * 1.15;
      plot(cvP, pts, (q) => q.v, (q) => q.p, 'v', 'p', 0, vmax, 0, pmax, 0);
      const smin = Math.min(0, ...pts.map((q) => q.s)), smax = Math.max(0, ...pts.map((q) => q.s)), pad = Math.max(0.08, (smax - smin) * 0.25);
      const Tmax = Math.max(...pts.map((q) => q.T)) * 1.12;
      plot(cvS, pts, (q) => q.s, (q) => q.T, 's', 'T', smin - pad, smax + pad, 0, Tmax, 0);
      const kj = (x) => `${x > 0.05 ? '+' : ''}${fr(Math.abs(x) < 0.05 ? 0 : x, 1)}`;
      ui.querySelector('.big').textContent = `W = ${kj(B.W)} kJ/kg · Q = ${kj(B.Q)} kJ/kg`;
      ui.querySelector('.small').textContent = `État 2 : p = ${fr(B.b.p / 100, 2)} bar · v = ${fr(B.b.v, 3)} m³/kg · T = ${fr(B.b.T, 0)} K`;
      ui.querySelector('.tbil tbody').innerHTML = [['ΔU = cv·ΔT', kj(B.dU) + ' kJ/kg'], ['ΔH = cp·ΔT', kj(B.dH) + ' kJ/kg'], ['ΔS = cv·ln(T₂/T₁) + r·ln(v₂/v₁)', `${B.dS > 0.0005 ? '+' : ''}${fr(Math.abs(B.dS) < 0.0005 ? 0 : B.dS, 3)} kJ/(kg·K)`], ['Vérification : Q + W = ΔU', `${fr(B.Q + B.W, 1)} = ${fr(B.dU, 1)}`]].map(([a, b]) => `<tr><th scope="row">${a}</th><td>${b}</td></tr>`).join('');
      ui.querySelector('.kr-o').textContent = fr(+kr.value, 1); ui.querySelector('.nn-o').textContent = fr(+nn.value, 2);
    }
    function setKind(v) { k = v; ui.querySelector('.nn').hidden = k !== 'n'; ui.querySelector('.hint').textContent = HINT[k]; run(); }
    const run = () => { stop(); stop = play(1600, (p) => { t = ease(p); draw(); }); };
    ui.querySelectorAll(':scope > .seg:first-child button').forEach((b) => b.addEventListener('click', () => { ui.querySelectorAll(':scope > .seg:first-child button').forEach((x) => x.setAttribute('aria-pressed', x === b)); setKind(b.dataset.k); }));
    ui.querySelectorAll('.dir button').forEach((b) => b.addEventListener('click', () => { ui.querySelectorAll('.dir button').forEach((x) => x.setAttribute('aria-pressed', x === b)); dir = +b.dataset.d; run(); }));
    [kr, nn].forEach((x) => x.addEventListener('input', () => { t = 1; draw(); }));
    setKind('v');
    const u1 = onResize(cvP, 220, draw), u2 = onResize(cvS, 220, draw);
    return () => { stop(); u1(); u2(); };
  }

  window.ForgeViz = { crystal, fec, traction, pv, cycles, transfo, faraday, titrage, cinetique, rheo, reynolds, gauss, FeC };
})();
