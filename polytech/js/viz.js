// Visualisations interactives (canvas, sans bibliothèque).
(function () {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const css = (n) => getComputedStyle(document.documentElement).getPropertyValue(n).trim();

  function setupCanvas(cv, h) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = cv.clientWidth || 320;
    cv.width = w * dpr; cv.height = h * dpr; cv.style.height = h + 'px';
    const g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { g, w, h };
  }
  function loop(fn) {
    let id, alive = true;
    const step = (t) => { if (!alive) return; fn(t); if (!reduce) id = requestAnimationFrame(step); };
    id = requestAnimationFrame(step);
    return () => { alive = false; cancelAnimationFrame(id); };
  }
  const el = (html) => { const d = document.createElement('div'); d.innerHTML = html.trim(); return d.firstChild; };

  // ---------- Mailles cristallines ----------
  function crystal(root) {
    const ui = el(`<div class="viz">
      <div class="seg" role="tablist">
        <button data-k="cc" class="on">CC</button><button data-k="cfc">CFC</button><button data-k="hc">HC</button>
      </div>
      <canvas aria-label="Modèle 3D de la maille, glisse pour tourner"></canvas>
      <div class="facts"></div>
      <p class="hint">Glisse le doigt sur le modèle pour le faire tourner.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'), facts = ui.querySelector('.facts');
    const DATA = {
      cc: { n: 2, z: 8, c: '0,68', ex: 'Fe α, Cr, W, Mo', pts: [] },
      cfc: { n: 4, z: 12, c: '0,74', ex: 'Cu, Al, Ni, Au, Fe γ', pts: [] },
      hc: { n: 6, z: 12, c: '0,74', ex: 'Zn, Mg, Co, Ti α', pts: [] }
    };
    const corners = []; for (const x of [-1, 1]) for (const y of [-1, 1]) for (const z of [-1, 1]) corners.push([x, y, z, 'c']);
    DATA.cc.pts = [...corners, [0, 0, 0, 'i']];
    DATA.cfc.pts = [...corners, [1, 0, 0, 'f'], [-1, 0, 0, 'f'], [0, 1, 0, 'f'], [0, -1, 0, 'f'], [0, 0, 1, 'f'], [0, 0, -1, 'f']];
    const hex = []; for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; hex.push([Math.cos(a), Math.sin(a)]); }
    DATA.hc.pts = [];
    for (const z of [-1.1, 1.1]) { for (const [x, y] of hex) DATA.hc.pts.push([x, z, y, 'c']); DATA.hc.pts.push([0, z, 0, 'f']); }
    for (let i = 0; i < 3; i++) { const a = i * 2 * Math.PI / 3 + Math.PI / 6; DATA.hc.pts.push([0.577 * Math.cos(a), 0, 0.577 * Math.sin(a), 'i']); }
    const edgesCube = []; for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) { const a = corners[i], b = corners[j]; if (Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 2) edgesCube.push([a, b]); }
    const edgesHex = []; for (const z of [-1.1, 1.1]) for (let i = 0; i < 6; i++) edgesHex.push([[hex[i][0], z, hex[i][1]], [hex[(i + 1) % 6][0], z, hex[(i + 1) % 6][1]]]);
    for (let i = 0; i < 6; i++) edgesHex.push([[hex[i][0], -1.1, hex[i][1]], [hex[i][0], 1.1, hex[i][1]]]);
    let k = 'cc', ry = 0.6, rx = -0.35, drag = null;
    const show = () => { const d = DATA[k]; facts.innerHTML = `<span><b>${d.n}</b> atomes / maille</span><span><b>${d.z}</b> voisins</span><span>compacité <b>${d.c}</b></span><span class="ex">${d.ex}</span>`; };
    ui.querySelectorAll('.seg button').forEach((b) => b.onclick = () => { ui.querySelectorAll('.seg button').forEach((x) => x.classList.toggle('on', x === b)); k = b.dataset.k; show(); if (reduce) draw(); });
    cv.addEventListener('pointerdown', (e) => { drag = [e.clientX, e.clientY]; cv.setPointerCapture(e.pointerId); });
    cv.addEventListener('pointermove', (e) => { if (!drag) return; ry += (e.clientX - drag[0]) * 0.01; rx += (e.clientY - drag[1]) * 0.01; drag = [e.clientX, e.clientY]; if (reduce) draw(); });
    cv.addEventListener('pointerup', () => drag = null);
    let S = setupCanvas(cv, 260);
    const proj = (p) => {
      let [x, y, z] = p; const cy = Math.cos(ry), sy = Math.sin(ry), cx = Math.cos(rx), sx = Math.sin(rx);
      [x, z] = [x * cy - z * sy, x * sy + z * cy]; [y, z] = [y * cx - z * sx, y * sx + z * cx];
      const s = Math.min(S.w, S.h) * 0.28, f = 4 / (4 + z);
      return [S.w / 2 + x * s * f, S.h / 2 + y * s * f, z, f];
    };
    const col = { c: '#9fb3c8', f: '#ff8a3d', i: '#5fb3ff' };
    function draw() {
      const { g, w, h } = S; g.clearRect(0, 0, w, h);
      g.strokeStyle = css('--line') || '#33404d'; g.lineWidth = 1.2;
      for (const [a, b] of (k === 'hc' ? edgesHex : edgesCube)) { const p = proj(a), q = proj(b); g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); }
      const pts = DATA[k].pts.map((p) => [proj(p), p[3]]).sort((a, b) => b[0][2] - a[0][2]);
      const base = Math.min(w, h) * (k === 'cc' ? 0.075 : 0.065);
      for (const [[x, y, , f], t] of pts) {
        const r = base * f; const gr = g.createRadialGradient(x - r / 3, y - r / 3, r / 5, x, y, r);
        gr.addColorStop(0, '#fff'); gr.addColorStop(0.35, col[t]); gr.addColorStop(1, '#0b0f14');
        g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
      }
    }
    show();
    const stop = loop(() => { if (!drag) ry += 0.006; draw(); });
    if (reduce) draw();
    return stop;
  }

  // ---------- Diagramme Fe-C simplifié ----------
  const FeC = {
    liq: (c) => c <= 4.3 ? 1538 - (1538 - 1147) * c / 4.3 : 1147 + (1252 - 1147) * (c - 4.3) / (6.67 - 4.3),
    sol: (c) => c <= 2.11 ? 1538 - (1538 - 1147) * c / 2.11 : 1147,
    a3: (c) => 912 - (912 - 727) * c / 0.77,
    acm: (c) => 727 + (1147 - 727) * (c - 0.77) / (2.11 - 0.77),
    a2: (T) => 0.022 * (912 - T) / (912 - 727), // limite ferrite / ferrite+austénite
    region(c, T) {
      if (T >= this.liq(c)) return { n: 'Liquide', d: 'Tout est fondu.' };
      if (T >= 1147 || (c <= 2.11 && T >= this.sol(c))) {
        if (T >= this.sol(c) || c > 2.11) return c > 4.3 ? { n: 'Liquide + cémentite', d: 'Des cristaux de Fe₃C flottent dans le liquide.' } : { n: 'Liquide + austénite', d: 'L’austénite cristallise dans le liquide.' };
      }
      if (T >= 727) {
        if (c > 2.11) return { n: 'Austénite + cémentite (fonte, lédéburite)', d: 'Fonte : présence de lédéburite.' };
        if (c > 0.77) return T >= this.acm(c) ? { n: 'Austénite γ', d: 'Fer CFC : tout le carbone est dissous.' } : { n: 'Austénite + cémentite', d: 'De la cémentite se forme aux joints de grains.' };
        if (T >= this.a3(c)) return { n: 'Austénite γ', d: 'Fer CFC : tout le carbone est dissous.' };
        if (c <= this.a2(T)) return { n: 'Ferrite α', d: 'Fer CC presque pur.' };
        return { n: 'Ferrite + austénite', d: 'La ferrite proeutectoïde apparaît.' };
      }
      if (c <= 0.022 * T / 727) return { n: 'Ferrite α', d: 'Fer CC presque pur.' };
      let d;
      if (Math.abs(c - 0.77) < 0.015) d = 'Acier eutectoïde : 100 % perlite.';
      else if (c < 0.77) { const p = (c - 0.022) / (0.77 - 0.022); d = `Acier hypoeutectoïde : ≈ ${Math.round(p * 100)} % perlite, ${100 - Math.round(p * 100)} % ferrite proeutectoïde.`; }
      else if (c <= 2.11) { const p = (6.67 - c) / (6.67 - 0.77); d = `Acier hypereutectoïde : ≈ ${Math.round(p * 100)} % perlite, ${100 - Math.round(p * 100)} % cémentite proeutectoïde.`; }
      else d = 'Fonte blanche : perlite + cémentite + lédéburite transformée.';
      const fa = (6.67 - c) / (6.67 - 0.022);
      return { n: 'Ferrite + cémentite', d: d + ` Phases : ≈ ${Math.round(fa * 100)} % ferrite, ${100 - Math.round(fa * 100)} % cémentite (règle des leviers).` };
    }
  };

  function fec(root) {
    const ui = el(`<div class="viz">
      <canvas aria-label="Diagramme fer-carbone. Touche pour placer le point."></canvas>
      <div class="readout"><div class="big"></div><div class="small"></div></div>
      <label>Carbone : <b class="vc"></b> %<input type="range" min="0" max="6.67" step="0.01" value="0.4" class="rc"></label>
      <label>Température : <b class="vt"></b> °C<input type="range" min="400" max="1600" step="1" value="700" class="rt"></label>
      <button class="ghost cool">▶ Refroidir lentement</button>
      <p class="hint">Diagramme simplifié (zone δ omise). Touche le diagramme pour déplacer le point.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'), rc = ui.querySelector('.rc'), rt = ui.querySelector('.rt');
    let S = setupCanvas(cv, 300); const pad = { l: 40, r: 10, t: 12, b: 26 };
    const X = (c) => pad.l + (S.w - pad.l - pad.r) * c / 6.67, Y = (T) => pad.t + (S.h - pad.t - pad.b) * (1600 - T) / 1200;
    const invX = (x) => (x - pad.l) / (S.w - pad.l - pad.r) * 6.67, invY = (y) => 1600 - (y - pad.t) / (S.h - pad.t - pad.b) * 1200;
    function line(g, pts) { g.beginPath(); pts.forEach(([c, T], i) => i ? g.lineTo(X(c), Y(T)) : g.moveTo(X(c), Y(T))); g.stroke(); }
    function draw() {
      const { g, w, h } = S; g.clearRect(0, 0, w, h);
      const c = +rc.value, T = +rt.value;
      // zones colorées
      const fills = [
        ['rgba(255,90,60,.18)', [[0, 1600], [6.67, 1600], [6.67, 1252], [4.3, 1147], [0, 1538]]],
        ['rgba(95,179,255,.16)', [[0, 1538], [2.11, 1147], [0.77, 727], [0, 912]]],
        ['rgba(126,224,161,.12)', [[0, 727], [6.67, 727], [6.67, 400], [0, 400]]]
      ];
      for (const [f, poly] of fills) { g.fillStyle = f; g.beginPath(); poly.forEach(([a, b], i) => i ? g.lineTo(X(a), Y(b)) : g.moveTo(X(a), Y(b))); g.closePath(); g.fill(); }
      g.strokeStyle = css('--ink-2') || '#c9d4de'; g.lineWidth = 1.6;
      line(g, [[0, 1538], [4.3, 1147], [6.67, 1252]]);
      line(g, [[0, 1538], [2.11, 1147], [6.67, 1147]]);
      line(g, [[0, 912], [0.77, 727], [2.11, 1147]]);
      line(g, [[0, 727], [6.67, 727]]);
      g.setLineDash([3, 3]); line(g, [[2.11, 400], [2.11, 1147]]); line(g, [[0.77, 400], [0.77, 727]]); g.setLineDash([]);
      g.fillStyle = css('--ink-3') || '#8796a5'; g.font = '11px system-ui';
      for (const t of [400, 727, 912, 1147, 1538]) g.fillText(t, 2, Y(t) + 4);
      for (const cc of [0, 0.77, 2.11, 4.3, 6.67]) { const t = String(cc).replace('.', ','); g.fillText(t, Math.min(X(cc) - 8, w - g.measureText(t).width - 2), h - 8); }
      g.fillStyle = css('--ink') || '#eef3f7'; g.font = '600 12px system-ui';
      g.fillText('L', X(3), Y(1450)); g.fillText('γ', X(0.6), Y(1000)); g.fillText('α + Fe₃C', X(3), Y(560)); g.fillText('γ + Fe₃C', X(3.3), Y(950));
      // point
      g.fillStyle = '#ff8a3d'; g.strokeStyle = '#fff'; g.lineWidth = 2;
      g.beginPath(); g.arc(X(c), Y(T), 7, 0, 7); g.fill(); g.stroke();
      const r = FeC.region(c, T);
      ui.querySelector('.big').textContent = r.n; ui.querySelector('.small').textContent = r.d;
      ui.querySelector('.vc').textContent = c.toFixed(2).replace('.', ','); ui.querySelector('.vt').textContent = T;
    }
    rc.oninput = rt.oninput = draw;
    const place = (e) => { const b = cv.getBoundingClientRect(); rc.value = Math.max(0, Math.min(6.67, invX(e.clientX - b.left))); rt.value = Math.round(Math.max(400, Math.min(1600, invY(e.clientY - b.top)))); draw(); };
    let down = false;
    cv.addEventListener('pointerdown', (e) => { down = true; place(e); });
    cv.addEventListener('pointermove', (e) => down && place(e));
    addEventListener('pointerup', () => down = false);
    let timer = null;
    ui.querySelector('.cool').onclick = (e) => {
      if (timer) { clearInterval(timer); timer = null; e.target.textContent = '▶ Refroidir lentement'; return; }
      rt.value = 1600; e.target.textContent = '■ Arrêter';
      timer = setInterval(() => { rt.value = +rt.value - 6; draw(); if (+rt.value <= 400) { clearInterval(timer); timer = null; e.target.textContent = '▶ Refroidir lentement'; } }, 40);
    };
    draw();
    return () => timer && clearInterval(timer);
  }

  // ---------- Essai de traction ----------
  function traction(root) {
    const MAT = {
      acier: { n: 'Acier doux (S235)', E: 210000, Re: 250, Rm: 400, A: 25 },
      cuivre: { n: 'Cuivre recuit', E: 120000, Re: 70, Rm: 220, A: 45 },
      alu: { n: 'Alliage d’aluminium 6061-T6', E: 69000, Re: 275, Rm: 310, A: 12 }
    };
    const ui = el(`<div class="viz">
      <div class="seg"><button data-k="acier" class="on">Acier</button><button data-k="cuivre">Cuivre</button><button data-k="alu">Alu</button></div>
      <canvas aria-label="Courbe contrainte-déformation animée"></canvas>
      <div class="readout"><div class="big"></div><div class="small"></div></div>
      <button class="ghost go">▶ Lancer l’essai</button>
      <p class="hint">Valeurs typiques de manuel, pour comparer.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'); let S = setupCanvas(cv, 280);
    let k = 'acier', p = 1, run = false;
    // courbe : élastique, plateau léger, écrouissage jusqu'à Rm à 0.75 A, striction jusqu'à A
    function curve(m, e) {
      const ee = m.Re / m.E * 100, eu = m.A * 0.72;
      if (e <= ee) return e / 100 * m.E;
      if (e <= eu) { const u = (e - ee) / (eu - ee); return m.Re + (m.Rm - m.Re) * Math.sin(u * Math.PI / 2); }
      const u = (e - eu) / (m.A - eu); return m.Rm - (m.Rm * 0.22) * u * u;
    }
    function draw() {
      const { g, w, h } = S; g.clearRect(0, 0, w, h); const m = MAT[k];
      const pl = 38, pb = 24, W = w * 0.62 - pl, H = h - pb - 14, maxE = 50, maxS = 450;
      const X = (e) => pl + W * e / maxE, Y = (s) => 10 + H * (1 - s / maxS);
      g.strokeStyle = css('--line') || '#33404d'; g.beginPath(); g.moveTo(pl, 10); g.lineTo(pl, 10 + H); g.lineTo(pl + W, 10 + H); g.stroke();
      g.fillStyle = css('--ink-3') || '#8796a5'; g.font = '11px system-ui'; g.fillText('σ (MPa)', 2, 10); g.fillText('ε (%)', pl + W - 26, h - 6);
      for (const s of [100, 200, 300, 400]) g.fillText(s, 6, Y(s) + 4);
      const eNow = p * m.A; g.strokeStyle = '#7ee0a1'; g.lineWidth = 2.4; g.beginPath();
      for (let e = 0; e <= eNow; e += m.A / 300) { const s = curve(m, e); e ? g.lineTo(X(e), Y(s)) : g.moveTo(X(e), Y(s)); }
      g.stroke();
      const sNow = curve(m, eNow); g.fillStyle = '#7ee0a1'; g.beginPath(); g.arc(X(eNow), Y(sNow), 4, 0, 7); g.fill();
      if (p > 0.05) { g.setLineDash([3, 3]); g.strokeStyle = '#ffd166'; g.beginPath(); g.moveTo(pl, Y(m.Re)); g.lineTo(pl + W, Y(m.Re)); g.stroke(); g.setLineDash([]); g.fillStyle = '#ffd166'; g.fillText('Re', pl + W - 18, Y(m.Re) - 3); }
      if (p > 0.72) { g.fillStyle = '#ff8a3d'; g.fillText('Rm', X(m.A * 0.72) - 6, Y(m.Rm) - 6); }
      // éprouvette
      const cx = w * 0.82, L0 = H * 0.55, L = L0 * (1 + eNow / 100), top = 10 + (H - L) / 2;
      const neck = p > 0.72 ? (p - 0.72) / 0.28 : 0, wid = 16 * (1 - eNow / 300);
      g.fillStyle = '#6b7a89'; g.fillRect(cx - 18, top - 16, 36, 16); g.fillRect(cx - 18, top + L, 36, 16);
      g.fillStyle = '#b8c4cf';
      if (p >= 1) { g.fillRect(cx - wid / 2, top, wid, L / 2 - 4); g.fillRect(cx - wid / 2, top + L / 2 + 4, wid, L / 2 - 4); }
      else { g.beginPath(); g.moveTo(cx - wid / 2, top); g.lineTo(cx - wid / 2 + neck * wid * 0.32, top + L / 2); g.lineTo(cx - wid / 2, top + L); g.lineTo(cx + wid / 2, top + L); g.lineTo(cx + wid / 2 - neck * wid * 0.32, top + L / 2); g.lineTo(cx + wid / 2, top); g.closePath(); g.fill(); }
      const phase = p >= 1 ? 'Rupture' : eNow <= m.Re / m.E * 100 * 1.05 ? 'Domaine élastique' : p < 0.72 ? 'Déformation plastique (écrouissage)' : 'Striction';
      ui.querySelector('.big').textContent = `${m.n} — ${phase}`;
      ui.querySelector('.small').textContent = `E = ${m.E / 1000} GPa · Re = ${m.Re} MPa · Rm = ${m.Rm} MPa · A = ${m.A} %`;
    }
    ui.querySelectorAll('.seg button').forEach((b) => b.onclick = () => { ui.querySelectorAll('.seg button').forEach((x) => x.classList.toggle('on', x === b)); k = b.dataset.k; p = 1; draw(); });
    ui.querySelector('.go').onclick = () => { p = 0; run = true; if (reduce) { p = 1; draw(); } };
    const stop = loop(() => { if (run) { p = Math.min(1, p + 0.004); if (p >= 1) run = false; } draw(); });
    draw();
    return stop;
  }

  // ---------- Diagramme P-V ----------
  function pv(root) {
    const ui = el(`<div class="viz">
      <div class="seg"><button data-k="iso" class="on">Isotherme</button><button data-k="adia">Adiabatique</button><button data-k="isobare">Isobare</button></div>
      <canvas aria-label="Détente d'un gaz parfait sur diagramme P-V"></canvas>
      <div class="readout"><div class="big"></div><div class="small"></div></div>
      <p class="hint">1 mol d’air (γ = 1,4), de 1 L à 3 L, départ à 300 K. Travail fourni par le gaz = aire colorée.</p></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'); let S = setupCanvas(cv, 260);
    const R = 8.314, n = 1, T1 = 300, V1 = 1e-3, V2 = 3e-3, P1 = n * R * T1 / V1, gam = 1.4;
    let k = 'iso', t = 0;
    const P = (V) => k === 'iso' ? P1 * V1 / V : k === 'adia' ? P1 * Math.pow(V1 / V, gam) : P1;
    const work = (V) => k === 'iso' ? n * R * T1 * Math.log(V / V1) : k === 'adia' ? (P1 * V1 - P(V) * V) / (gam - 1) : P1 * (V - V1);
    function draw() {
      const { g, w, h } = S; g.clearRect(0, 0, w, h);
      const pl = 44, W = w * 0.66 - pl, H = h - 40, Pmax = P1 * 1.1;
      const X = (V) => pl + W * (V - 0.5e-3) / 3e-3, Y = (p) => 10 + H * (1 - p / Pmax);
      const Vn = V1 + (V2 - V1) * t;
      g.fillStyle = 'rgba(255,209,102,.25)'; g.beginPath(); g.moveTo(X(V1), Y(0));
      for (let V = V1; V <= Vn; V += 2e-5) g.lineTo(X(V), Y(P(V)));
      g.lineTo(X(Vn), Y(0)); g.closePath(); g.fill();
      g.strokeStyle = css('--line') || '#33404d'; g.beginPath(); g.moveTo(pl, 10); g.lineTo(pl, 10 + H); g.lineTo(pl + W, 10 + H); g.stroke();
      g.strokeStyle = '#ffd166'; g.lineWidth = 2.4; g.beginPath();
      for (let V = V1; V <= V2; V += 2e-5) V === V1 ? g.moveTo(X(V), Y(P(V))) : g.lineTo(X(V), Y(P(V)));
      g.stroke();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(X(Vn), Y(P(Vn)), 5, 0, 7); g.fill();
      g.fillStyle = css('--ink-3') || '#8796a5'; g.font = '11px system-ui'; g.fillText('P (bar)', 2, 12); g.fillText('V (L)', pl + W - 24, h - 8);
      for (const b of [5, 10, 20]) g.fillText(b, 14, Y(b * 1e5) + 4);
      for (const v of [1, 2, 3]) g.fillText(v, X(v * 1e-3) - 3, h - 18);
      // piston
      const cx = w * 0.84, cw = 46, base = 10 + H, top = 10, ch = H, hp = ch * (Vn / 3.4e-3);
      g.strokeStyle = css('--ink-2') || '#c9d4de'; g.lineWidth = 2; g.strokeRect(cx - cw / 2, top, cw, ch);
      g.fillStyle = k === 'adia' ? 'rgba(95,179,255,.35)' : 'rgba(255,138,61,.35)'; g.fillRect(cx - cw / 2 + 2, base - hp, cw - 4, hp);
      g.fillStyle = '#9fb3c8'; g.fillRect(cx - cw / 2 + 2, base - hp - 8, cw - 4, 8);
      const Tn = P(Vn) * Vn / (n * R);
      ui.querySelector('.big').textContent = `Travail fourni : ${Math.round(work(Vn))} J`;
      ui.querySelector('.small').textContent = `V = ${(Vn * 1000).toFixed(2).replace('.', ',')} L · P = ${(P(Vn) / 1e5).toFixed(1).replace('.', ',')} bar · T = ${Math.round(Tn)} K`;
    }
    ui.querySelectorAll('.seg button').forEach((b) => b.onclick = () => { ui.querySelectorAll('.seg button').forEach((x) => x.classList.toggle('on', x === b)); k = b.dataset.k; t = 0; if (reduce) { t = 1; draw(); } });
    const stop = loop(() => { t += 0.005; if (t > 1.25) t = 0; const tt = t; t = Math.min(1, t); draw(); t = tt; });
    if (reduce) { t = 1; draw(); }
    return stop;
  }

  // ---------- Loi de Faraday ----------
  function faraday(root) {
    const ui = el(`<div class="viz">
      <canvas aria-label="Cellule d'électrolyse animée"></canvas>
      <label>Courant : <b class="vi"></b> A<input type="range" min="1" max="500" value="100" class="ri"></label>
      <label>Durée : <b class="vh"></b> h<input type="range" min="1" max="48" value="24" class="rh"></label>
      <label>Rendement de courant : <b class="ve"></b> %<input type="range" min="60" max="100" value="90" class="re"></label>
      <div class="readout"><div class="big"></div><div class="small"></div></div></div>`);
    root.appendChild(ui);
    const cv = ui.querySelector('canvas'); let S = setupCanvas(cv, 200);
    const ri = ui.querySelector('.ri'), rh = ui.querySelector('.rh'), re = ui.querySelector('.re');
    const ions = Array.from({ length: 26 }, () => ({ x: Math.random(), y: Math.random(), s: 0.3 + Math.random() }));
    function calc() {
      const I = +ri.value, h = +rh.value, e = +re.value / 100;
      const m = 63.55 * I * h * 3600 / (2 * 96485);
      ui.querySelector('.vi').textContent = I; ui.querySelector('.vh').textContent = h; ui.querySelector('.ve').textContent = re.value;
      ui.querySelector('.big').textContent = `Cuivre déposé : ${(m * e / 1000).toFixed(2).replace('.', ',')} kg`;
      ui.querySelector('.small').textContent = `Théorique : ${(m / 1000).toFixed(2).replace('.', ',')} kg · m = 63,55 × ${I} × ${h * 3600} / (2 × 96 485)`;
    }
    ri.oninput = rh.oninput = re.oninput = calc;
    function draw() {
      const { g, w, h } = S; g.clearRect(0, 0, w, h);
      g.fillStyle = 'rgba(95,179,255,.18)'; g.fillRect(20, 30, w - 40, h - 40);
      g.strokeStyle = css('--ink-2') || '#c9d4de'; g.strokeRect(20, 30, w - 40, h - 40);
      g.fillStyle = '#7a8894'; g.fillRect(48, 14, 14, h - 34);
      g.fillStyle = '#c8743f'; g.fillRect(w - 62, 14, 14, h - 34);
      g.fillStyle = css('--ink-3') || '#8796a5'; g.font = '11px system-ui'; g.fillText('Anode (+)', 30, 10); g.fillText('Cathode (−)', w - 96, 10);
      const speed = +ri.value / 6000;
      g.font = '600 10px system-ui';
      for (const o of ions) {
        o.x += speed * o.s; if (o.x > 1) { o.x = 0; o.y = Math.random(); }
        const x = 70 + (w - 140) * o.x, y = 40 + (h - 60) * o.y;
        g.fillStyle = '#5fb3ff'; g.beginPath(); g.arc(x, y, 6, 0, 7); g.fill();
        g.fillStyle = '#0b0f14'; g.fillText('2+', x - 5, y + 3);
      }
    }
    calc();
    return loop(draw);
  }

  window.ForgeViz = { crystal, fec, traction, pv, faraday, FeC };
})();
