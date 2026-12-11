// Forge : accueil, cours, séance guidée (mode concentration), révision, Demander, Mes cours.
const C = window.FORGE_COURSES, U = window.FORGE_UNITS, V = window.ForgeViz, NB = window.ForgeNotebook;
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const main = $('#main');
const byId = (id) => C.find((c) => c.id === id);
const short = (c) => c.court || c.titre;
let cleanup = [];

// ---------- Données de l'étudiant (restent sur l'appareil) ----------
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* stockage plein ou bloqué */ } }
};
const P = {
  get: () => store.get('forge_p', { c: {}, cards: {}, days: [] }),
  save: (p) => store.set('forge_p', p),
  touch() { const p = this.get(), d = today(); if (!p.days.includes(d)) p.days.push(d); this.save(p); },
  streak() { const s = new Set(this.get().days); let n = 0; const d = new Date(); while (s.has(today(d))) { n++; d.setDate(d.getDate() - 1); } return n; },
  course(id) { return this.get().c[id] || { step: -1, best: 0 }; },
  setCourse(id, v) { const p = this.get(); p.c[id] = { ...this.course(id), ...v }; this.save(p); },
  read(id) { return (this.get().r || {})[id] || []; },
  markRead(id, k) { const p = this.get(); p.r = p.r || {}; p.r[id] = [...new Set([...(p.r[id] || []), k])].sort((a, b) => a - b); this.save(p); }
};
function today(d = new Date()) { return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; }
const cotes = () => store.get('forge_cotes', {});
const pct = (c) => { const s = P.course(c.id); return Math.round(100 * (0.6 * Math.min(1, (s.step + 1) / c.etapes.length) + 0.4 * s.best)); };
// Un long cours est découpé en chapitres : une séance = un chapitre (environ 10 minutes).
const exemples = (c) => c.exemples || (c.exemple ? [c.exemple] : []);
const chapters = (c) => (c.chapitres || [null]).map((t, k) => ({ k, t, idx: c.etapes.map((e, i) => (c.chapitres ? e.ch === k : true) ? i : -1).filter((i) => i >= 0) }));
const currentChapter = (c) => { const st = P.course(c.id).step; const ch = chapters(c).find((x) => x.idx.some((i) => i > st)); return ch ? ch.k : 0; };
const minutes = (c) => Math.max(5, Math.round(c.etapes.length * 1.2 + c.quiz.length * 0.6 + (exemples(c).length ? 2 : 0)));
const allCards = () => C.flatMap((c) => c.cartes.map(([a, b], k) => ({ id: `${c.id}:${k}`, a, b, c })));
const dueCards = () => { const p = P.get(), now = Date.now(); return allCards().filter((x) => p.cards[x.id] && p.cards[x.id].due <= now); };
function nextCourse() {
  const g = cotes();
  const open = C.filter((c) => pct(c) < 100);
  open.sort((a, b) => ((g[a.id] ?? 99) < 10 ? -1 : 0) - ((g[b.id] ?? 99) < 10 ? -1 : 0) || (g[a.id] ?? 99) - (g[b.id] ?? 99) || pct(b) - pct(a) || a.n - b.n);
  return open[0] || C[0];
}

function toast(t) { const el = $('#toast'); el.textContent = t; el.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove('on'), 2600); }
const Voice = {
  speak(text, btn) {
    if (!('speechSynthesis' in window)) return toast('La lecture à voix haute n’existe pas sur ce navigateur.');
    if (speechSynthesis.speaking) { speechSynthesis.cancel(); if (btn) btn.textContent = 'Écouter'; return; }
    const u = new SpeechSynthesisUtterance(text.replace(/[*#_`]/g, '').replace(/\[(\d+)\]/g, ''));
    u.lang = 'fr-FR'; const v = speechSynthesis.getVoices().find((x) => x.lang.startsWith('fr')); if (v) u.voice = v;
    u.onend = () => btn && (btn.textContent = 'Écouter'); if (btn) btn.textContent = 'Arrêter la lecture';
    speechSynthesis.speak(u);
  }
};

// ---------- Accueil ----------
function home() {
  const n = nextCourse(), due = dueCards().length, st = P.streak(), g = cotes();
  const steps = C.reduce((a, c) => a + Math.max(0, P.course(c.id).step + 1), 0), total = C.reduce((a, c) => a + c.etapes.length, 0);
  const done = C.filter((c) => pct(c) === 100).length;
  const date = new Intl.DateTimeFormat('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).format(new Date());
  const h = new Date().getHours(), hi = h < 5 || h >= 18 ? 'Bonsoir.' : 'Bonjour.';
  main.innerHTML = `
    <section class="greet">
      <h1 class="serif">Aujourd’hui : ${esc(short(n).charAt(0).toLowerCase() + short(n).slice(1))}</h1>
      <p class="muted">${hi} ${esc(date.charAt(0).toUpperCase() + date.slice(1))}. Séance de ${minutes(n)} minutes, une notion à la fois. Tu peux t’arrêter quand tu veux.</p>
      <div class="row"><a class="btn" href="#/s/${n.id}">Commencer la séance</a>${due ? `<a class="btn-quiet" href="#/review">Réviser ${due} carte${due > 1 ? 's' : ''}</a>` : ''}</div>
    </section>
    <section class="tiles" aria-label="Ta progression">
      <div class="tile"><p>Cartes à revoir</p><p class="num">${due}</p><p class="cap">${due ? 'Quelques minutes suffisent' : 'Rien d’urgent'}</p></div>
      <div class="tile"><p>Jours d’affilée</p><p class="num">${st}</p><p class="cap">${st ? 'Continue demain' : 'Commence aujourd’hui'}</p></div>
      <div class="tile"><p>Notions vues</p><p class="num">${steps}<span class="of"> / ${total}</span></p><p class="cap">Sur les 17 cours</p></div>
      <div class="tile"><p>Cours terminés</p><p class="num">${done}<span class="of"> / 17</span></p><p class="cap">Quiz réussi compris</p></div>
    </section>
    <h2 class="sec">Programme du Bac 2 Métallurgie</h2>
    <div class="units">${U.map((u) => { const cs = C.filter((c) => c.ue === u.id); return `
      <section class="panel unit"><header><h3>${esc(u.titre)}</h3><span class="chip">${(n => `${n} crédit${n > 1 ? 's' : ''}`)(cs.reduce((a, c) => a + c.credits, 0))}</span></header>
      <ul class="courses">${cs.map((c) => { const p = pct(c), pr = (g[c.id] ?? 99) < 10; return `
        <li><a href="#/c/${c.id}"><span class="t">${esc(c.titre)}</span><span class="meta">${pr ? '<span class="pill warn">Prioritaire</span>' : ''}<span class="cr">${c.credits} cr.</span></span>
        <span class="bar" role="img" aria-label="Progression ${p} %"><i style="width:${p}%"></i></span></a></li>`; }).join('')}</ul></section>`; }).join('')}</div>
    <p class="muted foot">Les notions suivent le programme 2025-2026. Ajoute tes propres notes dans <a href="#/sources">Mes cours</a> : l’assistant répondra à partir d’elles. Pour mettre un cours en priorité, entre tes cotes dans Mes cours.</p>`;
}

// ---------- Page d'un cours ----------
function course(id) {
  const c = byId(id); if (!c) return (location.hash = '#/');
  P.touch(); if (P.course(id).step < 0) P.setCourse(id, { step: -1, seen: 1 });
  const u = U.find((x) => x.id === c.ue);
  main.innerHTML = `
    <p class="crumb"><a href="#/">Programme</a> · ${esc(u.titre)} · ${c.credits} crédits</p>
    <h1>${esc(c.titre)}</h1>
    <p class="lead">${esc(c.resume)}</p>
    <div class="row"><a class="btn" href="#/s/${c.id}">${c.chapitres ? `Séance guidée · chapitre ${currentChapter(c) + 1}` : `Séance guidée · ${minutes(c)} min`}</a><button type="button" class="btn-quiet" id="listen">Écouter</button><a class="btn-quiet" href="#/ask?q=${encodeURIComponent(c.titre)}">Poser une question</a></div>
    ${c.viz ? '<div id="viz"></div>' : ''}${Object.values(c.vizCh || {}).map((v) => `<div class="vizx" data-v="${v}"></div>`).join('')}${c.id === 'metgen' ? '<a class="panel lab-card" href="#/lab/haut-fourneau"><span class="t">Laboratoire : le haut-fourneau en 3D</span><span class="muted">Ouvre-le, touche chaque zone et fais varier le bilan matière.</span><span class="go">Ouvrir le laboratoire</span></a>' : ''}
    ${c.cours ? '<section id="cc" aria-labelledby="cc-t"><h2 class="sec" id="cc-t">Le cours complet</h2><p class="muted">Chargement du cours…</p></section>' : ''}
    <h2 class="sec">${c.cours ? 'Les notions en bref (révision)' : 'Les notions'}</h2>${c.source ? `<p class="muted src-note">${esc(c.source)}</p>` : ''}
    ${chapters(c).map((ch) => `${ch.t ? `<div class="chap"><h3>${ch.k + 1}. ${esc(ch.t)}</h3><a class="btn-quiet" href="#/s/${c.id}/${ch.k}">Séance</a></div>` : ''}<ol class="notions">${ch.idx.map((i) => { const e = c.etapes[i]; return `<li class="${i <= P.course(id).step ? 'seen' : ''}"><details><summary>${esc(e.t)}</summary><p>${esc(e.x)}</p>${e.src ? `<p class="src-ref">${esc(e.src)}</p>` : ''}</details></li>`; }).join('')}</ol>`).join('')}
    ${exemples(c).length ? `<h2 class="sec">${exemples(c).length > 1 ? 'Exemples résolus' : 'Exemple résolu'}</h2>${exemples(c).map((_, k) => `<div class="panel ex" data-k="${k}"></div>`).join('')}` : ''}
    <h2 class="sec">Formules</h2><div class="panel"><table class="formulas"><tbody>${c.formules.map(([a, b]) => `<tr><th scope="row">${esc(a)}</th><td><code>${esc(b)}</code></td></tr>`).join('')}</tbody></table></div>
    <h2 class="sec">À retenir</h2><div class="panel"><ul class="keys">${c.retenir.map((r) => `<li>${esc(r)}</li>`).join('')}</ul></div>
    <h2 class="sec">Teste-toi</h2><div id="quiz"></div>`;
  if (c.viz) cleanup.push(V[c.viz]($('#viz')));
  if (c.cours) coursToc(c);
  main.querySelectorAll('.vizx').forEach((el) => cleanup.push(V[el.dataset.v](el)));
  main.querySelectorAll('.ex').forEach((b) => worked(b, exemples(c)[+b.dataset.k]));
  $('#listen').onclick = (e) => Voice.speak(`${c.titre}. ${c.resume} ${c.etapes.map((x) => x.t + '. ' + x.x).join(' ')}`, e.currentTarget);
  quiz($('#quiz'), c, c.quiz, (s) => P.setCourse(c.id, { best: Math.max(P.course(c.id).best, s) }));
}

// ---------- Cours complet : le texte du cours, chapitre par chapitre ----------
const loadCours = () => import('./cours.js');
async function coursToc(c) {
  const box = $('#cc'); if (!box) return;
  try {
    const CO = await loadCours(), chs = await CO.load(c.id), lu = P.read(c.id);
    if (!box.isConnected) return;
    const next = chs.findIndex((_, k) => !lu.includes(k)), k0 = next < 0 ? 0 : next;
    const words = (ch) => CO.chapterWords(ch);
    box.innerHTML = `<h2 class="sec" id="cc-t">Le cours complet</h2>
      <p class="lead-s">Le cours en entier, au niveau de l’université : démonstrations, équations et exercices corrigés. ${lu.length ? `Tu as lu ${lu.length} chapitre${lu.length > 1 ? 's' : ''} sur ${chs.length}.` : `${chs.length} chapitres.`}</p>
      <div class="row"><a class="btn" href="#/cours/${c.id}/${k0}">${lu.length ? 'Reprendre au chapitre ' + (k0 + 1) : 'Lire le chapitre 1'}</a></div>
      <ol class="cc-list">${chs.map((ch, k) => `<li class="${lu.includes(k) ? 'lu' : ''}"><a href="#/cours/${c.id}/${k}"><span class="t">${CO.inline(ch.t)}</span><span class="m">${Math.max(5, Math.round(words(ch) / 100))} min de lecture · ${CO.chapterCounts(ch)}${lu.includes(k) ? ' · lu' : ''}</span></a></li>`).join('')}</ol>`;
  } catch (e) { console.error(e); box.innerHTML = '<h2 class="sec">Le cours complet</h2><p>Le cours n’a pas pu se charger. Vérifie ta connexion, puis réessaie.</p>'; }
}
async function coursView(id, kArg) {
  const c = byId(id); if (!c || !c.cours) return (location.hash = '#/');
  P.touch();
  main.innerHTML = '<p class="muted">Chargement du chapitre…</p>';
  try {
    const CO = await loadCours(); await CO.loadKatex(); const chs = await CO.load(id);
    const k = Math.min(Math.max(0, +kArg || 0), chs.length - 1), ch = chs[k], { html, exs } = CO.chapterHTML(ch);
    if (!location.hash.startsWith(`#/cours/${id}`)) return; // l'étudiant est parti pendant le chargement
    const lu = P.read(id).includes(k);
    main.innerHTML = `<div class="readbar" aria-hidden="true"><i></i></div>
      <article class="cours">
        <p class="crumb"><a href="#/c/${c.id}">${esc(c.titre)}</a> · Chapitre ${k + 1} sur ${chs.length}</p>
        <h1>${CO.inline(ch.t)}</h1>
        ${html}
        <div class="cfoot">
          <button type="button" class="btn${lu ? '-quiet' : ''}" id="lu" ${lu ? 'aria-pressed="true"' : ''}>${lu ? 'Chapitre lu' : 'J’ai lu ce chapitre'}</button>
          <nav class="cnav" aria-label="Chapitres">${k > 0 ? `<a class="btn-quiet" href="#/cours/${id}/${k - 1}">Chapitre précédent</a>` : ''}${k < chs.length - 1 ? `<a class="btn-quiet" href="#/cours/${id}/${k + 1}">Chapitre suivant : ${CO.inline(chs[k + 1].t)}</a>` : `<a class="btn-quiet" href="#/c/${id}">Retour au cours</a>`}</nav>
        </div>
      </article>`;
    CO.bind(main, exs);
    // Schémas interactifs dans le texte : 2D (viz.js) ou 3D (thermo3d.js, chargé seulement ici).
    main.querySelectorAll('.cviz').forEach((fig) => {
      const v = fig.dataset.v, box = document.createElement('div'); fig.prepend(box);
      if (v.startsWith('surface3d')) import('./thermo3d.js').then((m) => { if (fig.isConnected) cleanup.push(m.mount(box, { surf: v.split(':')[1] })); }).catch((e) => { console.error(e); box.textContent = 'Le schéma 3D n’a pas pu se charger.'; });
      else if (V[v]) cleanup.push(V[v](box));
    });
    $('#lu').onclick = (e) => { P.markRead(id, k); e.currentTarget.className = 'btn-quiet'; e.currentTarget.textContent = 'Chapitre lu'; e.currentTarget.setAttribute('aria-pressed', 'true'); toast(k < chs.length - 1 ? 'Noté. Le prochain chapitre t’attend.' : 'Noté. Tu as fini le cours.'); };
    const bar = $('.readbar i');
    const onScroll = () => { const h = document.documentElement; bar.style.transform = `scaleX(${Math.min(1, h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight))})`; };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
    cleanup.push(() => removeEventListener('scroll', onScroll));
  } catch (e) { console.error(e); main.innerHTML = '<p>Le chapitre n’a pas pu se charger. Vérifie ta connexion, puis réessaie.</p>'; }
}

// Exemple résolu : on révèle une étape à la fois.
function worked(box, ex) {
  let i = 0;
  const draw = () => {
    box.innerHTML = `${ex.src ? `<p class="src-ref">${esc(ex.src)}</p>` : ''}<p class="q">${esc(ex.q)}</p><p class="muted">Essaie d’abord sur papier. Ensuite, découvre la solution étape par étape.</p>
      <ol class="pas">${ex.pas.slice(0, i).map((s) => `<li>${esc(s)}</li>`).join('')}</ol>
      ${i > ex.pas.length ? `<p class="answer">${esc(ex.r)}</p>` : ''}
      ${i <= ex.pas.length ? `<button type="button" class="btn-quiet ws">${i === 0 ? 'Voir la première étape' : i < ex.pas.length ? 'Étape suivante' : 'Voir la réponse'}</button>` : ''}`;
    const b = box.querySelector('.ws'); if (b) b.onclick = () => { i++; draw(); box.querySelector('.ws')?.focus(); };
  };
  draw();
}

function quiz(box, c, qs, onEnd) {
  let good = 0, done = 0;
  box.innerHTML = qs.map((q, k) => `<fieldset class="panel q" data-k="${k}"><legend>${esc(q.q)}</legend><div class="choices">${q.c.map((x, j) => `<button type="button" data-j="${j}">${esc(x)}</button>`).join('')}</div><p class="expl" aria-live="polite" hidden></p></fieldset>`).join('') + '<div class="panel score" hidden></div>';
  box.querySelectorAll('.q').forEach((el) => {
    const q = qs[+el.dataset.k];
    el.querySelectorAll('.choices button').forEach((b) => b.addEventListener('click', () => {
      if (el.dataset.done) return; el.dataset.done = 1; done++;
      const ok = +b.dataset.j === q.r; if (ok) good++;
      b.classList.add(ok ? 'ok' : 'ko'); el.querySelectorAll('.choices button')[q.r].classList.add('ok');
      el.querySelectorAll('.choices button').forEach((x) => x.setAttribute('aria-disabled', 'true'));
      const ex = el.querySelector('.expl'); ex.hidden = false; ex.textContent = (ok ? 'Juste. ' : 'Pas tout à fait. ') + q.e;
      if (done === qs.length) {
        const s = good / qs.length; onEnd && onEnd(s);
        const sc = box.querySelector('.score'); sc.hidden = false;
        sc.innerHTML = `<p class="num">${good} / ${qs.length}</p><p>${s === 1 ? 'Tout est juste.' : s >= 0.6 ? 'Bien. Relis l’explication des erreurs.' : 'Refais la séance guidée, puis reviens au quiz.'}</p><button type="button" class="btn-quiet">Refaire le quiz</button>`;
        sc.querySelector('button').onclick = () => quiz(box, c, qs, onEnd);
      }
    }));
  });
}

// ---------- Séance guidée (mode concentration) ----------
// Ordre : une question d'abord (deviner aide à retenir), une notion par écran,
// une question toutes les deux notions, l'exemple résolu, puis le rappel libre.
function session(id, chArg) {
  const c = byId(id); if (!c) return (location.hash = '#/');
  document.body.classList.add('focus'); P.touch();
  const chs = chapters(c), ch = chs[chArg != null && chs[+chArg] ? +chArg : currentChapter(c)];
  const inCh = (x) => !c.chapitres || x.ch === ch.k;
  const qs = c.quiz.filter(inCh); const first = qs.shift();
  const screens = first ? [{ k: 'pre', q: first }] : [];
  const vizK = (ch.k === 0 || !c.chapitres) ? c.viz : (c.vizCh || {})[ch.k];
  ch.idx.forEach((i, j) => {
    screens.push({ k: 'step', e: c.etapes[i], i, j });
    if (j === 0 && vizK) screens.push({ k: 'viz' });
    if (j % 2 === 1 && qs.length) screens.push({ k: 'check', q: qs.shift() });
  });
  qs.forEach((q) => screens.push({ k: 'check', q }));
  const ex = exemples(c).find(inCh); if (ex) screens.push({ k: 'ex' });
  screens.push({ k: 'recall' }, { k: 'end' });
  let i = 0, good = 0, asked = 0; const t0 = Date.now();
  main.innerHTML = `<div class="focusbar"><a class="btn-quiet" href="#/c/${c.id}">Quitter</a><div class="track" role="progressbar" aria-label="Avancement de la séance" aria-valuemin="0" aria-valuemax="${screens.length}"><i></i></div><span class="muted" id="cnt"></span></div><section class="stage" id="stage" aria-live="polite"></section>`;
  const stage = $('#stage');
  const next = () => { i++; show(); };
  const nav = (label = 'Continuer', dis = false) => `<div class="row end"><button type="button" class="btn" id="nx" ${dis ? 'disabled' : ''}>${label}</button></div>`;
  function ask(q, pre) {
    stage.innerHTML = `<p class="kicker">${pre ? 'Avant de commencer, devine' : 'Vérifie'}</p><h2 class="big-q">${esc(q.q)}</h2>
      <div class="choices">${q.c.map((x, j) => `<button type="button" data-j="${j}">${esc(x)}</button>`).join('')}</div><p class="expl" hidden></p>${nav('Continuer', true)}`;
    stage.querySelectorAll('.choices button').forEach((b) => b.onclick = () => {
      if (stage.dataset.ans) return; stage.dataset.ans = 1;
      const ok = +b.dataset.j === q.r; if (!pre) { asked++; if (ok) good++; }
      b.classList.add(ok ? 'ok' : 'ko'); stage.querySelectorAll('.choices button')[q.r].classList.add('ok');
      const ex = stage.querySelector('.expl'); ex.hidden = false;
      ex.textContent = (ok ? 'Juste. ' : pre ? 'Pas grave : tu viens de préparer ton cerveau à la réponse. ' : 'Pas tout à fait. ') + q.e;
      const nx = $('#nx'); nx.disabled = false; nx.focus();
    });
  }
  function show() {
    cleanup.forEach((f) => typeof f === 'function' && f()); cleanup = [];
    delete stage.dataset.ans;
    const s = screens[i];
    $('.track i').style.width = `${Math.round(100 * i / (screens.length - 1))}%`;
    $('.track').setAttribute('aria-valuenow', i); $('#cnt').textContent = `${Math.min(i + 1, screens.length)} / ${screens.length}`;
    stage.classList.remove('in'); void stage.offsetWidth; stage.classList.add('in');
    if (s.k === 'pre' || s.k === 'check') ask(s.q, s.k === 'pre');
    else if (s.k === 'step') {
      stage.innerHTML = `<p class="kicker">${c.chapitres ? `Chapitre ${ch.k + 1} · ` : ''}Notion ${s.j + 1} sur ${ch.idx.length}</p><h2 class="big-q">${esc(s.e.t)}</h2><p class="read">${esc(s.e.x)}</p>
        <div class="row"><button type="button" class="btn-quiet" id="say">Écouter</button></div>${nav()}`;
      $('#say').onclick = (e) => Voice.speak(s.e.t + '. ' + s.e.x, e.currentTarget);
      if (s.i > P.course(c.id).step) P.setCourse(c.id, { step: s.i });
    } else if (s.k === 'viz') {
      stage.innerHTML = `<p class="kicker">Manipule</p><h2 class="big-q">Touche le schéma et change les réglages.</h2><div id="sv"></div>${nav()}`;
      cleanup.push(V[vizK]($('#sv')));
    } else if (s.k === 'ex') {
      stage.innerHTML = `<p class="kicker">Exemple résolu</p><div id="sx"></div>${nav()}`; worked($('#sx'), ex);
    } else if (s.k === 'recall') {
      stage.innerHTML = `<p class="kicker">Rappel libre</p><h2 class="big-q">Sans regarder, écris ce que tu as retenu.</h2>
        <label class="sr" for="rec">Ce que tu as retenu</label><textarea id="rec" rows="6" placeholder="Trois idées, une formule, un exemple…" autocomplete="off"></textarea>
        <div class="row"><button type="button" class="btn-quiet" id="cmp">Comparer avec l’essentiel</button></div><ul class="keys" id="kk" hidden>${c.retenir.filter((r, k) => !c.retenirCh || c.retenirCh[k] === ch.k).map((r) => `<li>${esc(r)}</li>`).join('')}</ul>${nav('Terminer')}`;
      $('#cmp').onclick = () => { $('#kk').hidden = false; };
    } else {
      const s2 = asked ? good / asked : 1, mins = Math.max(1, Math.round((Date.now() - t0) / 60000));
      P.setCourse(c.id, { step: Math.max(P.course(c.id).step, ch.idx[ch.idx.length - 1]), best: Math.max(P.course(c.id).best, s2) });
      const cards = c.cartes.map((x, k) => [x, k]).filter(([x]) => !c.chapitres || x[2] === ch.k);
      const p = P.get(); cards.forEach(([, k]) => { const id2 = `${c.id}:${k}`; if (!p.cards[id2]) p.cards[id2] = { box: 0, due: Date.now() + 864e5 - 36e5 }; }); P.save(p);
      const nx = nextCourse();
      stage.innerHTML = `<p class="kicker">Séance terminée</p><h2 class="big-q serif">${good} bonne${good > 1 ? 's' : ''} réponse${good > 1 ? 's' : ''} sur ${asked}, en ${mins} minute${mins > 1 ? 's' : ''}.</h2>
        <p class="read">${cards.length} cartes de ${c.chapitres ? 'ce chapitre' : 'ce cours'} reviendront demain. Les revoir au bon moment fixe la mémoire bien mieux que relire.</p>
        <div class="row"><a class="btn" href="#/">Retour à l’accueil</a>${c.chapitres && chs[ch.k + 1] ? `<a class="btn-quiet" href="#/s/${c.id}/${ch.k + 1}">Chapitre suivant : ${esc(chs[ch.k + 1].t)}</a>` : nx.id !== c.id ? `<a class="btn-quiet" href="#/s/${nx.id}">Séance suivante : ${esc(short(nx))}</a>` : ''}</div>`;
      $('.track i').style.width = '100%'; return;
    }
    const nb = $('#nx'); if (nb) nb.onclick = next;
    stage.querySelector('h2')?.setAttribute('tabindex', '-1'); stage.querySelector('h2')?.focus({ preventScroll: true });
  }
  const key = (e) => { if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA' && $('#nx') && !$('#nx').disabled && e.target.tagName !== 'BUTTON') next(); };
  document.addEventListener('keydown', key); cleanupRoute.push(() => document.removeEventListener('keydown', key));
  show();
}

// ---------- Réviser ----------
function review() {
  const due = dueCards().sort(() => Math.random() - 0.5); // cours mélangés : on reconnaît mieux chaque notion
  const learned = Object.keys(P.get().cards).length;
  main.innerHTML = `<h1>Réviser</h1><p class="lead">${due.length ? `${due.length} carte${due.length > 1 ? 's' : ''} à revoir aujourd’hui, de plusieurs cours mélangés. Réponds dans ta tête, puis retourne la carte.` : learned ? 'Rien à revoir aujourd’hui. Les cartes reviendront juste avant que tu les oublies.' : 'Les cartes d’un cours arrivent ici après sa première séance guidée.'}</p><div id="deck"></div>`;
  if (!due.length) { $('#deck').innerHTML = `<a class="btn" href="#/s/${nextCourse().id}">Faire une séance</a>`; return; }
  let i = 0;
  const show = () => {
    if (i >= due.length) { $('#deck').innerHTML = `<div class="panel"><h2 class="sec">Tout est revu pour aujourd’hui.</h2><a class="btn" href="#/">Retour à l’accueil</a></div>`; return; }
    const x = due[i];
    $('#deck').innerHTML = `<p class="muted">${esc(short(x.c))} · ${i + 1} sur ${due.length}</p>
      <button type="button" class="flash" aria-label="Retourner la carte"><span class="f">${esc(x.a)}</span><span class="b" hidden>${esc(x.b)}</span></button>
      <div class="row grade" hidden><button type="button" class="btn-quiet" data-g="0">À revoir</button><button type="button" class="btn-quiet" data-g="1">Hésitant</button><button type="button" class="btn" data-g="2">Je savais</button></div>`;
    const f = $('.flash'); f.onclick = () => { f.classList.add('flip'); f.querySelector('.b').hidden = false; $('.grade').hidden = false; };
    main.querySelectorAll('.grade button').forEach((b) => b.onclick = () => {
      const g = +b.dataset.g, p = P.get(), box = g === 0 ? 0 : Math.min(5, ((p.cards[x.id] || {}).box || 0) + g);
      p.cards[x.id] = { box, due: Date.now() + [0.007, 1, 3, 7, 14, 30][box] * 864e5 - (box ? 36e5 : 0) }; P.save(p); P.touch(); i++; show();
    });
  };
  show();
}

// ---------- Demander ----------
function md(t) {
  let h = esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/`([^`]+)`/g, '<code>$1</code>').replace(/^#{1,4}\s*(.+)$/gm, '<b>$1</b>');
  h = h.replace(/(?:^|\n)((?:\s*(?:[-*•]|\d+[.)])\s+.+(?:\n|$))+)/g, (m, l) => '<ul>' + l.trim().split('\n').map((x) => `<li>${x.replace(/^\s*(?:[-*•]|\d+[.)])\s+/, '')}</li>`).join('') + '</ul>');
  return h.replace(/\[(\d+(?:\s*,\s*\d+)*)\]/g, (m, ns) => ns.split(',').map((n) => `<button type="button" class="cite" data-n="${n.trim()}" aria-label="Source ${n.trim()}">${n.trim()}</button>`).join('')).replace(/\n/g, '<br>');
}
function highlight(text, q) { let h = esc(text); for (const w of NB.tokens(q).filter((x) => x.length > 2)) h = h.replace(new RegExp(`\\b(${w}[a-zà-ÿ]*)`, 'gi'), '<mark>$1</mark>'); return h; }
const passage = (p, n, q) => `<div class="passage" data-p="${n}"><p class="src">[${n}] ${esc(p.src)}${p.page ? ' · page ' + p.page : ''}</p><p>${highlight(p.text.slice(0, 600), q)}${p.text.length > 600 ? '…' : ''}</p>${p.lesson ? (p.chap != null ? `<a href="#/cours/${p.lesson}/${p.chap}">Ouvrir le chapitre</a>` : `<a href="#/c/${p.lesson}">Ouvrir le cours</a>`) : ''}</div>`;
function askView(q0) {
  main.innerHTML = `<h1>Demander</h1><p class="lead">Pose ta question. Forge cherche d’abord dans les cours et dans tes notes, puis explique simplement et cite ses sources.</p>
    <div class="chat" id="chat"></div>
    <form class="composer" id="f"><label class="sr" for="q">Ta question</label><textarea id="q" rows="1" placeholder="Ex. : pourquoi la trempe durcit l’acier ?" autocomplete="off"></textarea><button class="btn" type="submit">Envoyer</button></form>
    <div class="row modes" role="group" aria-label="Type de réponse"><button type="button" class="btn-quiet" data-m="debutant">Explique simplement</button><button type="button" class="btn-quiet" data-m="resume">Fiche de révision</button><button type="button" class="btn-quiet" data-m="quiz">Quiz sur ce sujet</button></div>`;
  const chat = $('#chat'), q = $('#q');
  const send = async (text, mode = 'question') => {
    if (!text.trim()) { q.focus(); return toast('Écris d’abord ta question ou le sujet.'); }
    P.touch();
    chat.insertAdjacentHTML('beforeend', `<div class="msg me">${esc(text)}</div><div class="msg bot"><p class="muted">Recherche dans tes cours…</p></div>`);
    const box = chat.lastElementChild; box.scrollIntoView({ behavior: 'smooth', block: 'end' });
    const r = await NB.ask(text, mode);
    if (r.ai) {
      box.innerHTML = `<div class="answer-text">${md(r.text)}</div><div class="row"><button type="button" class="btn-quiet listen">Écouter</button><button type="button" class="btn-quiet show">Voir les ${r.hits.length} sources</button></div><div class="srcs" hidden>${r.hits.map((h, k) => passage(h, k + 1, text)).join('')}</div>`;
      box.querySelector('.listen').onclick = (e) => Voice.speak(r.text, e.currentTarget);
      box.querySelector('.show').onclick = () => { const s = box.querySelector('.srcs'); s.hidden = !s.hidden; };
      box.querySelectorAll('.cite').forEach((b) => b.onclick = () => { const s = box.querySelector('.srcs'); s.hidden = false; s.querySelector(`[data-p="${b.dataset.n}"]`)?.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
    } else if (r.hits.length) {
      box.innerHTML = `${r.error ? `<p class="warn-text">${esc(r.error)}</p>` : ''}<p>Voici les passages qui en parlent.${r.error ? '' : ' Pour une explication complète, active l’assistant dans Mes cours.'}</p>${r.hits.slice(0, 3).map((h, k) => passage(h, k + 1, text)).join('')}`;
    } else box.innerHTML = '<p>Rien trouvé sur ce sujet dans les cours ni dans tes notes. Essaie d’autres mots, ou ajoute ton cours dans <a href="#/sources">Mes cours</a>.</p>';
  };
  $('#f').onsubmit = (e) => { e.preventDefault(); const t = q.value; q.value = ''; send(t); };
  q.onkeydown = (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#f').requestSubmit(); } };
  main.querySelectorAll('.modes button').forEach((b) => b.onclick = () => { const t = q.value.trim(); if (!t) { q.focus(); return toast('Écris le sujet dans la case, puis choisis le type de réponse.'); } q.value = ''; send(t, b.dataset.m); });
  if (q0) send(q0, 'debutant');
}

// ---------- Mes cours ----------
// ---------- Sauvegarde dans un fichier ----------
// Forge n'a pas de serveur : la sauvegarde est un fichier JSON que l'étudiant garde et recharge ailleurs.
// La clé Gemini n'y est jamais mise.
async function backupData() {
  return { app: 'forge', v: 1, date: new Date().toISOString(), p: P.get(), cotes: cotes(), sources: await NB.Sources.all().catch(() => []) };
}
// Fusion sans perte : on garde le plus avancé des deux côtés.
function mergeProgress(a, b) {
  const out = { c: { ...a.c }, cards: { ...a.cards }, days: [...new Set([...(a.days || []), ...(b.days || [])])].sort() };
  for (const [k, v] of Object.entries(b.c || {})) { const o = out.c[k] || { step: -1, best: 0 }; out.c[k] = { ...o, ...v, step: Math.max(o.step, v.step ?? -1), best: Math.max(o.best || 0, v.best || 0) }; }
  for (const [k, v] of Object.entries(b.cards || {})) { const o = out.cards[k]; if (!o || v.box > o.box || (v.box === o.box && v.due > o.due)) out.cards[k] = v; }
  out.r = { ...(a.r || {}) };
  for (const [k, v] of Object.entries(b.r || {})) out.r[k] = [...new Set([...(out.r[k] || []), ...v])].sort((x, y) => x - y);
  return out;
}
async function restoreData(d) {
  if (!d || d.app !== 'forge' || !d.p) throw new Error('Ce fichier n’est pas une sauvegarde Forge.');
  P.save(mergeProgress(P.get(), d.p));
  if (d.cotes && typeof d.cotes === 'object') store.set('forge_cotes', { ...d.cotes, ...cotes() });
  let n = 0; for (const src of d.sources || []) if (src && src.id && typeof src.text === 'string') { await NB.Sources.put(src); n++; }
  return n;
}
const ago = (iso) => { if (!iso) return 'jamais'; const d = Math.floor((Date.now() - Date.parse(iso)) / 864e5); return d <= 0 ? 'aujourd’hui' : d === 1 ? 'hier' : `il y a ${d} jours`; };

async function sources() {
  const list = await NB.Sources.all().catch(() => []), st = NB.Settings.get(), g = cotes();
  main.innerHTML = `<h1>Mes cours</h1><p class="lead">Tes notes, tes syllabus et tes réglages. Tout reste sur ce téléphone.</p>
    <h2 class="sec">Notes et syllabus</h2>
    <label class="drop" id="drop"><span class="t">Ajouter un PDF ou un fichier texte</span><span class="muted">Touche ici, ou glisse le fichier. Les PDF scannés (photos) ne sont pas lisibles.</span><input type="file" id="file" accept=".pdf,.txt,.md,application/pdf,text/plain" multiple class="sr"></label>
    <details class="panel"><summary>Coller du texte (notes, message, résumé)</summary>
      <label class="fl" for="pname">Titre</label><input type="text" id="pname" placeholder="Ex. : Métallurgie générale, chapitre 2…" autocomplete="off">
      <label class="fl" for="ptext">Texte</label><textarea id="ptext" rows="6" placeholder="Colle le texte ici…" autocomplete="off"></textarea>
      <button type="button" class="btn" id="padd">Ajouter ces notes</button></details>
    <div id="list"></div>
    <h2 class="sec">Assistant</h2>
    <div class="panel"><p>Pour des explications complètes, Forge utilise Gemini de Google, gratuit. Si le site a déjà son assistant, tu n’as rien à faire. Sinon, crée une clé sur aistudio.google.com (« Get API key ») et colle-la ici. Elle reste sur ce téléphone.</p>
      <p class="muted">Avec la version gratuite, Google peut lire les questions pour améliorer ses produits : n’y mets rien de personnel.</p>
      <label class="fl" for="key">Clé Gemini</label><input type="password" id="key" name="gemini-key" value="${esc(st.key || '')}" autocomplete="off" spellcheck="false" placeholder="AIza…">
      <div class="row"><button type="button" class="btn" id="ksave">Enregistrer et tester la clé</button>${st.key ? '<button type="button" class="btn-quiet" id="kdel">Retirer la clé</button>' : ''}</div>
      <p class="muted" id="kmsg" aria-live="polite">${st.model ? 'Modèle utilisé : ' + esc(st.model) : ''}</p></div>
    <h2 class="sec">Sauvegarde</h2>
    <div class="panel"><p>Ta progression, tes cartes, tes cotes et tes notes sont seulement sur cet appareil. Télécharge une sauvegarde de temps en temps, et ouvre-la sur ton ordinateur ou ton nouveau téléphone pour tout retrouver. Ta clé Gemini n’y est pas mise.</p>
      <div class="row"><button type="button" class="btn" id="bsave">Télécharger ma sauvegarde</button><button type="button" class="btn-quiet" id="bload">Restaurer une sauvegarde</button><input type="file" id="bfile" accept=".json,application/json" class="sr" tabindex="-1" aria-hidden="true"></div>
      <p class="muted" id="bmsg" aria-live="polite">Dernière sauvegarde : ${ago(store.get('forge_backup', null))}.</p></div>
    <h2 class="sec">Mes cotes (facultatif)</h2>
    <div class="panel"><p>Entre tes cotes sur 20. Les cours sous 10 passent en priorité dans tes séances. Elles ne quittent jamais ce téléphone.</p>
      <table class="cotes"><tbody>${C.map((c) => `<tr><th scope="row"><label for="g-${c.id}">${esc(c.titre)}</label></th><td><input type="number" inputmode="decimal" min="0" max="20" step="0.5" id="g-${c.id}" data-id="${c.id}" value="${g[c.id] ?? ''}" autocomplete="off"></td></tr>`).join('')}</tbody></table>
      <div class="row"><button type="button" class="btn" id="gsave">Enregistrer mes cotes</button></div></div>`;
  const render = (items) => {
    $('#list').innerHTML = items.length ? items.map((s) => `<div class="panel src"><input type="checkbox" class="sw" id="s-${s.id}" data-id="${s.id}" ${s.on !== false ? 'checked' : ''}><label for="s-${s.id}" class="name"><span class="t">${esc(s.name)}</span><span class="muted">${s.pages ? s.pages + ' pages · ' : ''}${Math.round(s.text.length / 1000)} k caractères · ${s.on !== false ? 'utilisé' : 'ignoré'} par l’assistant</span></label><button type="button" class="btn-quiet" data-del="${s.id}">Supprimer</button></div>`).join('') : '<p class="muted">Aucune note ajoutée pour l’instant.</p>';
    $('#list').querySelectorAll('[data-del]').forEach((b) => b.onclick = async () => { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Confirmer la suppression'; return; } await NB.Sources.del(b.dataset.del); sources(); });
    $('#list').querySelectorAll('.sw').forEach((b) => b.onchange = async () => { const s = items.find((x) => x.id === b.dataset.id); s.on = b.checked; await NB.Sources.put(s); render(items); });
  };
  render(list);
  const add = async (files) => {
    for (const f of files) {
      toast('Lecture de ' + f.name + '…');
      try {
        const { text, pages } = await NB.readFile(f);
        if (text.replace(/\[page \d+\]|\s/g, '').length < 50) { toast('Ce PDF ne contient pas de texte : c’est une image scannée.'); continue; }
        await NB.Sources.put({ id: crypto.randomUUID(), name: f.name.replace(/\.(pdf|txt|md)$/i, ''), text, pages, on: true, added: Date.now() });
        toast(f.name + ' ajouté.');
      } catch (e) { toast('Impossible de lire ' + f.name + '. Essaie un autre fichier.'); console.error(e); }
    }
    sources();
  };
  $('#file').onchange = (e) => add([...e.target.files]);
  const drop = $('#drop');
  drop.ondragover = (e) => { e.preventDefault(); drop.classList.add('over'); }; drop.ondragleave = () => drop.classList.remove('over');
  drop.ondrop = (e) => { e.preventDefault(); drop.classList.remove('over'); add([...e.dataTransfer.files]); };
  $('#padd').onclick = async () => {
    const t = $('#ptext').value.trim(); if (t.length < 50) { $('#ptext').focus(); return toast('Colle au moins quelques phrases.'); }
    await NB.Sources.put({ id: crypto.randomUUID(), name: $('#pname').value.trim() || 'Notes', text: t, pages: 0, on: true, added: Date.now() });
    toast('Notes ajoutées.'); sources();
  };
  $('#ksave').onclick = async () => {
    const key = $('#key').value.trim(); if (!key) { $('#key').focus(); return toast('Colle d’abord ta clé.'); }
    $('#kmsg').textContent = 'Test de la clé…';
    try { const model = await NB.pickModel(key); NB.Settings.set({ key, model }); $('#kmsg').textContent = 'Clé valide. Modèle : ' + model; toast('Assistant activé.'); }
    catch (e) { $('#kmsg').textContent = e.message + ' Vérifie la clé sur aistudio.google.com.'; }
  };
  const kd = $('#kdel'); if (kd) kd.onclick = () => { localStorage.removeItem('forge_ai'); sources(); };
  $('#bsave').onclick = async () => {
    const d = await backupData(), blob = new Blob([JSON.stringify(d)], { type: 'application/json' });
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `forge-sauvegarde-${today()}.json`;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
    store.set('forge_backup', d.date); $('#bmsg').textContent = 'Dernière sauvegarde : aujourd’hui. Garde le fichier dans tes Téléchargements ou sur Google Drive.';
  };
  $('#bload').onclick = () => $('#bfile').click();
  $('#bfile').onchange = async (e) => {
    const f = e.target.files[0]; if (!f) return;
    try { const n = await restoreData(JSON.parse(await f.text())); toast(`Sauvegarde restaurée${n ? ` avec ${n} note${n > 1 ? 's' : ''}` : ''}.`); sources(); }
    catch (err) { toast(err instanceof SyntaxError ? 'Ce fichier est abîmé ou n’est pas une sauvegarde Forge.' : err.message); }
  };
  $('#gsave').onclick = () => {
    const out = {}; main.querySelectorAll('.cotes input').forEach((i) => { const v = parseFloat(i.value.replace(',', '.')); if (!isNaN(v) && v >= 0 && v <= 20) out[i.dataset.id] = v; });
    store.set('forge_cotes', out); toast(`${Object.values(out).filter((v) => v < 10).length} cours en priorité.`);
  };
}

// ---------- Laboratoire (Three.js chargé seulement ici) ----------
function labView(id) {
  main.innerHTML = '<p class="muted">Chargement du laboratoire…</p>';
  const token = location.hash;
  import('./lab.js').then((L) => {
    if (location.hash !== token) return;
    cleanup.push(id ? L.blastFurnace(main, { Voice, toast }) : L.labIndex(main));
    P.touch();
  }).catch((e) => { console.error(e); main.innerHTML = '<p>Le laboratoire n’a pas pu se charger. Vérifie ta connexion, puis réessaie.</p>'; });
}

// ---------- Routeur ----------
let cleanupRoute = [];
function route() {
  [...cleanup, ...cleanupRoute].forEach((f) => typeof f === 'function' && f()); cleanup = []; cleanupRoute = [];
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  document.body.classList.remove('focus');
  const [path, qs] = location.hash.slice(1).split('?');
  const parts = (path || '/').split('/').filter(Boolean);
  const tab = { review: 'review', ask: 'ask', sources: 'sources', lab: 'lab' }[parts[0]] || 'home';
  document.querySelectorAll('.nav a').forEach((a) => a.dataset.tab === tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const st = P.streak(); $('#streak').textContent = st ? `${st} jour${st > 1 ? 's' : ''} d’affilée` : '';
  if (parts[0] === 'c') course(parts[1]);
  else if (parts[0] === 's') session(parts[1], parts[2]);
  else if (parts[0] === 'cours') coursView(parts[1], parts[2]);
  else if (parts[0] === 'ask') askView(new URLSearchParams(qs).get('q'));
  else if (parts[0] === 'review') review();
  else if (parts[0] === 'sources') sources();
  else if (parts[0] === 'lab') labView(parts[1]);
  else home();
  window.scrollTo(0, 0);
  main.focus({ preventScroll: true });
}
addEventListener('hashchange', route);
route();

if ('serviceWorker' in navigator && !navigator.webdriver) navigator.serviceWorker.register('sw.js').catch(() => {});
