// Application : routes, leçons, quiz, cartes mémoire, Demander, Mes cours.
const C = window.FORGE_COURSES, V = window.ForgeViz, NB = window.ForgeNotebook;
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const main = $('#main');
let cleanup = [];

// ---------- Progression (sur l'appareil) ----------
const P = {
  get: () => JSON.parse(localStorage.getItem('forge_p') || '{"c":{},"cards":{},"days":[]}'),
  save: (p) => localStorage.setItem('forge_p', JSON.stringify(p)),
  touch() { const p = this.get(); const d = new Date().toISOString().slice(0, 10); if (!p.days.includes(d)) p.days.push(d); this.save(p); },
  streak() { const days = new Set(this.get().days); let n = 0; const d = new Date(); while (days.has(d.toISOString().slice(0, 10))) { n++; d.setDate(d.getDate() - 1); } return n; },
  course(id) { return this.get().c[id] || { step: 0, best: 0 }; },
  setCourse(id, v) { const p = this.get(); p.c[id] = { ...this.course(id), ...v }; this.save(p); }
};
const pct = (c) => { const s = P.course(c.id); if (!s.seen) return 0; return Math.round(100 * (0.5 * Math.min(1, (s.step + 1) / c.etapes.length) + 0.5 * s.best)); };

function toast(t) { const el = $('#toast'); el.textContent = t; el.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove('on'), 2400); }
function confetti() {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const cols = ['#ff8a3d', '#ffd166', '#5fb3ff', '#7ee0a1'];
  for (let i = 0; i < 40; i++) { const d = document.createElement('i'); d.className = 'confetti'; d.style.left = Math.random() * 100 + 'vw'; d.style.background = cols[i % 4]; d.style.animationDelay = Math.random() * 0.4 + 's'; document.body.appendChild(d); setTimeout(() => d.remove(), 2200); }
}

// ---------- Lecture à voix haute ----------
const Voice = {
  speak(text, btn) {
    if (!('speechSynthesis' in window)) return toast('La lecture à voix haute n’est pas disponible sur ce navigateur.');
    if (speechSynthesis.speaking) { speechSynthesis.cancel(); if (btn) btn.textContent = '🔊 Écouter'; return; }
    const u = new SpeechSynthesisUtterance(text.replace(/[*#_`]/g, '').replace(/\[(\d+)\]/g, ''));
    u.lang = 'fr-FR'; u.rate = 1;
    const v = speechSynthesis.getVoices().find((v) => v.lang.startsWith('fr')); if (v) u.voice = v;
    u.onend = () => btn && (btn.textContent = '🔊 Écouter');
    if (btn) btn.textContent = '■ Arrêter';
    speechSynthesis.speak(u);
  }
};

// ---------- Vues ----------
function home() {
  const st = P.streak();
  main.innerHTML = `
    <section class="hero"><div class="glow"></div>
      <div class="eyebrow">Polytechnique · Métallurgie</div>
      <h1>Comprendre tes cours,<br>pas seulement les apprendre.</h1>
      <p class="muted">Des animations que tu manipules, des explications simples, et un assistant qui répond à partir de <b>tes</b> cours.</p>
      <div class="row"><a class="btn" href="#/c/${esc(nextCourse().id)}">Continuer : ${esc(nextCourse().titre)}</a><a class="ghost" href="#/ask">Poser une question</a></div>
    </section>
    <h2>Les cours</h2>
    <div class="grid">${C.map((c) => `
      <a class="course" href="#/c/${c.id}" style="--c:${c.couleur}">
        <div class="lvl">${esc(c.niveau)}</div><h3>${esc(c.titre)}</h3><p>${esc(c.resume)}</p>
        <div class="bar" aria-label="Progression ${pct(c)} %"><i style="width:${pct(c)}%"></i></div>
      </a>`).join('')}</div>
    <h2>Ton programme</h2>
    <div class="card"><p>Les intitulés exacts des cours changent d’une année à l’autre. Ajoute tes notes et tes syllabus dans <a href="#/sources">Mes cours</a> : l’assistant répondra à partir d’eux et citera la page.</p>
    <p class="muted">${st ? `🔥 ${st} jour${st > 1 ? 's' : ''} d’étude d’affilée.` : 'Étudie un peu chaque jour : ta série apparaîtra ici.'}</p></div>`;
}
function nextCourse() { return C.find((c) => pct(c) < 100) || C[0]; }

function lesson(id) {
  const c = C.find((x) => x.id === id); if (!c) return (location.hash = '#/');
  P.touch(); P.setCourse(id, { seen: 1 });
  let i = Math.min(P.course(id).step, c.etapes.length - 1);
  main.innerHTML = `
    <div class="eyebrow" style="color:${c.couleur}">${esc(c.niveau)}</div>
    <h1>${esc(c.titre)}</h1>
    <p class="muted">${esc(c.resume)}</p>
    <div class="row"><button class="ghost" id="listen">🔊 Écouter</button><a class="ghost" href="#/ask?q=${encodeURIComponent('Explique-moi ' + c.titre)}">✦ Poser une question</a></div>
    <div class="lesson-grid">
      <div id="viz"></div>
      <div>
        <section class="card story" aria-live="polite"><div class="dots">${c.etapes.map(() => '<i></i>').join('')}</div><div id="step"></div>
          <div class="row" style="justify-content:space-between"><button class="ghost" id="prev">‹ Avant</button><button class="btn" id="next">Suivant ›</button></div></section>
      </div>
    </div>
    <h2>Formules</h2><div class="card">${c.formules.map(([a, b]) => `<div class="formula"><span>${esc(a)}</span><code>${esc(b)}</code></div>`).join('')}</div>
    <h2>À retenir</h2><div class="card"><ul class="keys">${c.retenir.map((r) => `<li>${esc(r)}</li>`).join('')}</ul></div>
    <h2>Teste-toi</h2><div id="quiz"></div>`;
  cleanup.push(V[c.viz]($('#viz')));
  const show = () => {
    const e = c.etapes[i];
    $('#step').innerHTML = `<div class="step"><div class="muted">Étape ${i + 1} / ${c.etapes.length}</div><h3>${esc(e.t)}</h3><p>${esc(e.x)}</p></div>`;
    [...main.querySelectorAll('.dots i')].forEach((d, k) => d.classList.toggle('on', k <= i));
    $('#prev').disabled = i === 0; $('#next').textContent = i === c.etapes.length - 1 ? 'Au quiz ↓' : 'Suivant ›';
    if (i > P.course(id).step) P.setCourse(id, { step: i });
  };
  $('#prev').onclick = () => { if (i > 0) { i--; show(); } };
  $('#next').onclick = () => { if (i < c.etapes.length - 1) { i++; show(); } else $('#quiz').scrollIntoView({ behavior: 'smooth' }); };
  $('#listen').onclick = (ev) => Voice.speak(`${c.titre}. ${c.resume} ${c.etapes.map((e) => e.t + '. ' + e.x).join(' ')}`, ev.currentTarget);
  show(); quiz(c);
}

function quiz(c) {
  const box = $('#quiz'); let good = 0, done = 0;
  box.innerHTML = c.quiz.map((q, k) => `<div class="card q" data-k="${k}"><b>${k + 1}. ${esc(q.q)}</b><div class="choices">${q.c.map((x, j) => `<button data-j="${j}">${esc(x)}</button>`).join('')}</div><div class="expl" hidden></div></div>`).join('') + '<div class="card" id="score" hidden></div>';
  box.querySelectorAll('.q').forEach((el) => {
    const q = c.quiz[+el.dataset.k];
    el.querySelectorAll('.choices button').forEach((b) => b.onclick = () => {
      if (el.dataset.done) return; el.dataset.done = 1; done++;
      const j = +b.dataset.j; const ok = j === q.r; if (ok) good++;
      b.classList.add(ok ? 'ok' : 'ko'); el.querySelectorAll('.choices button')[q.r].classList.add('ok');
      const ex = el.querySelector('.expl'); ex.hidden = false; ex.textContent = (ok ? '✓ ' : '✗ ') + q.e;
      if (done === c.quiz.length) {
        const s = good / c.quiz.length; P.setCourse(c.id, { best: Math.max(P.course(c.id).best, s) });
        const sc = $('#score'); sc.hidden = false;
        sc.innerHTML = `<h3>${good} / ${c.quiz.length}</h3><p>${s === 1 ? 'Parfait. Passe au cours suivant.' : s >= 0.6 ? 'Bien. Relis les explications des erreurs.' : 'Reprends les étapes une par une, puis refais le quiz.'}</p><div class="row"><button class="ghost" id="redo">Refaire</button><a class="btn" href="#/review">Réviser les cartes</a></div>`;
        $('#redo').onclick = () => quiz(c);
        if (s === 1) confetti();
      }
    });
  });
}

// ---------- Demander ----------
function md(t) {
  // Markdown minimal, après échappement.
  let h = esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(^|\W)\*(?!\s)(.+?)\*(?=\W|$)/g, '$1<i>$2</i>').replace(/`([^`]+)`/g, '<code>$1</code>').replace(/^#{1,4}\s*(.+)$/gm, '<b>$1</b>');
  h = h.replace(/(?:^|\n)((?:\s*(?:[-*•]|\d+[.)])\s+.+(?:\n|$))+)/g, (m, list) => '<ul>' + list.trim().split('\n').map((l) => `<li>${l.replace(/^\s*(?:[-*•]|\d+[.)])\s+/, '')}</li>`).join('') + '</ul>');
  return h.replace(/\[(\d+(?:\s*,\s*\d+)*)\]/g, (m, ns) => ns.split(',').map((n) => `<button class="cite" data-n="${n.trim()}">${n.trim()}</button>`).join('')).replace(/\n/g, '<br>');
}
function highlight(text, q) {
  const words = NB.tokens(q).filter((w) => w.length > 2); let h = esc(text);
  for (const w of words) h = h.replace(new RegExp(`\\b(${w}[a-zà-ÿ]*)`, 'gi'), '<mark>$1</mark>');
  return h;
}
const passage = (p, n, q) => `<div class="passage" data-p="${n}"><b>[${n}] ${esc(p.src)}${p.page ? ' · page ' + p.page : ''}</b><br>${highlight(p.text.slice(0, 600), q)}${p.text.length > 600 ? '…' : ''}${p.lesson ? ` <a href="#/c/${p.lesson}">Ouvrir la leçon</a>` : ''}</div>`;

function ask(q0) {
  const hasKey = !!NB.Settings.get().key;
  main.innerHTML = `
    <h1>Demander</h1>
    <p class="muted">${hasKey ? 'L’assistant répond à partir des leçons et de tes cours, et cite ses sources.' : 'Sans clé IA, Forge te montre les passages de tes cours qui répondent. Ajoute une clé gratuite dans <a href="#/sources">Mes cours</a> pour des explications complètes.'}</p>
    <div class="chips"><button class="ghost" data-m="debutant">Explique comme à un débutant</button><button class="ghost" data-m="resume">Fiche de révision</button><button class="ghost" data-m="quiz">Quiz sur ce sujet</button></div>
    <div class="chat" id="chat"></div>
    <form class="composer" id="f"><textarea id="q" rows="1" placeholder="Ex. : Pourquoi la trempe durcit l’acier ?" aria-label="Ta question"></textarea><button class="btn" aria-label="Envoyer">➤</button></form>`;
  const chat = $('#chat'), q = $('#q');
  const send = async (text, mode = 'question') => {
    if (!text.trim()) return toast('Écris d’abord un sujet ou une question.');
    P.touch();
    chat.insertAdjacentHTML('beforeend', `<div class="msg me">${esc(text)}</div><div class="msg bot typing"><i></i><i></i><i></i></div>`);
    const wait = chat.lastElementChild; wait.scrollIntoView({ behavior: 'smooth', block: 'end' });
    const r = await NB.ask(text, mode);
    wait.classList.remove('typing');
    if (r.ai) {
      wait.innerHTML = `<div>${md(r.text)}</div><div class="row" style="margin-top:8px"><button class="ghost listen">🔊 Écouter</button><button class="ghost show">Sources (${r.hits.length})</button></div><div class="srcs" hidden>${r.hits.map((h, k) => passage(h, k + 1, text)).join('')}</div>`;
      wait.querySelector('.listen').onclick = (e) => Voice.speak(r.text, e.currentTarget);
      wait.querySelector('.show').onclick = () => { const s = wait.querySelector('.srcs'); s.hidden = !s.hidden; };
      wait.querySelectorAll('.cite').forEach((b) => b.onclick = () => { const s = wait.querySelector('.srcs'); s.hidden = false; s.querySelector(`[data-p="${b.dataset.n}"]`)?.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
    } else if (r.hits.length) {
      wait.innerHTML = `${r.error ? `<p>⚠️ ${esc(r.error)}</p>` : ''}<p>Voici les passages qui en parlent :</p>${r.hits.slice(0, 3).map((h, k) => passage(h, k + 1, text)).join('')}`;
    } else {
      wait.innerHTML = `<p>Je ne trouve rien sur ce sujet dans les leçons ni dans tes cours. Essaie d’autres mots, ou ajoute ton cours dans <a href="#/sources">Mes cours</a>.</p>`;
    }
  };
  $('#f').onsubmit = (e) => { e.preventDefault(); const t = q.value; q.value = ''; send(t); };
  q.onkeydown = (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#f').requestSubmit(); } };
  main.querySelectorAll('.chips button').forEach((b) => b.onclick = () => { const t = q.value.trim(); if (!t) { q.focus(); return toast('Écris le sujet dans la case, puis touche ce bouton.'); } q.value = ''; send(t, b.dataset.m); });
  if (q0) send(q0, 'debutant');
}

// ---------- Réviser (cartes mémoire, répétition espacée) ----------
function review() {
  const all = C.flatMap((c) => c.cartes.map(([a, b], k) => ({ id: `${c.id}:${k}`, a, b, cours: c.titre })));
  const p = P.get(); const now = Date.now();
  const due = all.filter((x) => !p.cards[x.id] || p.cards[x.id].due <= now);
  main.innerHTML = `<h1>Réviser</h1><p class="muted">${due.length} carte${due.length > 1 ? 's' : ''} à revoir aujourd’hui. Touche la carte pour voir la réponse.</p><div id="deck"></div>`;
  let i = 0;
  const show = () => {
    if (i >= due.length) { $('#deck').innerHTML = `<div class="card"><h3>Tout est revu pour aujourd’hui ✓</h3><p class="muted">Les cartes reviendront quand tu seras sur le point de les oublier.</p><a class="btn" href="#/">Retour aux cours</a></div>`; return; }
    const x = due[i];
    $('#deck').innerHTML = `<div class="muted">${esc(x.cours)} · ${i + 1} / ${due.length}</div><div class="flash" tabindex="0" role="button" aria-label="Retourner la carte"><div class="in"><div class="f">${esc(x.a)}</div><div class="b">${esc(x.b)}</div></div></div>
      <div class="row" id="grade" hidden><button class="ghost" data-g="0">Je ne savais pas</button><button class="ghost" data-g="1">Hésitant</button><button class="btn" data-g="2">Je savais</button></div>`;
    const f = main.querySelector('.flash'); const flip = () => { f.classList.toggle('flip'); $('#grade').hidden = false; };
    f.onclick = flip; f.onkeydown = (e) => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), flip());
    main.querySelectorAll('#grade button').forEach((b) => b.onclick = () => {
      const g = +b.dataset.g; const pp = P.get(); const box = g === 0 ? 0 : Math.min(5, ((pp.cards[x.id] || {}).box || 0) + g);
      const days = [0, 1, 3, 7, 14, 30][box]; pp.cards[x.id] = { box, due: Date.now() + days * 864e5 - 36e5 }; P.save(pp); P.touch();
      i++; show();
    });
  };
  show();
}

// ---------- Mes cours (sources + réglage IA) ----------
async function sources() {
  const list = await NB.Sources.all(); const st = NB.Settings.get();
  main.innerHTML = `
    <h1>Mes cours</h1>
    <p class="muted">Ajoute tes syllabus, notes et anciens examens. Ils restent sur ton téléphone. Forge s’en sert pour répondre et cite la page.</p>
    <label class="drop" id="drop" tabindex="0"><b>Ajouter un PDF ou un fichier texte</b><br><span class="muted">Touche ici, ou glisse le fichier</span><input type="file" id="file" accept=".pdf,.txt,.md,application/pdf,text/plain" multiple hidden></label>
    <details class="card" style="margin-top:12px"><summary>Ou coller du texte (notes, WhatsApp, photo transcrite)</summary>
      <input type="text" id="pname" placeholder="Titre, ex. : Métallurgie générale – chapitre 2" style="margin:8px 0"><textarea class="big" id="ptext" placeholder="Colle le texte ici"></textarea><button class="btn" id="padd" style="margin-top:8px">Ajouter</button></details>
    <div id="list">${list.length ? '' : '<p class="muted">Aucun cours ajouté pour l’instant.</p>'}</div>
    <h2>Assistant IA (gratuit)</h2>
    <div class="card">
      <p>Pour des explications complètes, Forge utilise Gemini de Google. Crée une clé gratuite sur <b>aistudio.google.com</b> (menu « Get API key »), puis colle-la ici. Elle reste sur ton appareil.</p>
      <p class="muted">Avec la clé gratuite, Google peut utiliser tes questions pour améliorer ses produits : n’y mets rien de personnel.</p>
      <input type="password" id="key" placeholder="Clé API Gemini" value="${esc(st.key || '')}" autocomplete="off">
      <div class="row" style="margin-top:8px"><button class="btn" id="ksave">Enregistrer et tester</button>${st.key ? '<button class="ghost" id="kdel">Retirer la clé</button>' : ''}</div>
      <p class="muted" id="kmsg">${st.model ? 'Modèle utilisé : ' + esc(st.model) : ''}</p>
    </div>`;
  const render = (items) => {
    if (!items.length) return;
    $('#list').innerHTML = items.map((s) => `<div class="card src"><input class="switch" type="checkbox" data-id="${s.id}" ${s.on !== false ? 'checked' : ''} aria-label="Utiliser ce cours"><div class="name"><b>${esc(s.name)}</b><div class="muted">${s.pages ? s.pages + ' pages · ' : ''}${Math.round(s.text.length / 1000)} k caractères</div></div><button class="ghost" data-del="${s.id}" aria-label="Supprimer">✕</button></div>`).join('');
    $('#list').querySelectorAll('[data-del]').forEach((b) => b.onclick = async () => { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Supprimer ?'; return; } await NB.Sources.del(b.dataset.del); sources(); });
    $('#list').querySelectorAll('.switch').forEach((b) => b.onchange = async () => { const s = items.find((x) => x.id === b.dataset.id); s.on = b.checked; await NB.Sources.put(s); });
  };
  render(list);
  const add = async (files) => {
    for (const f of files) {
      toast('Lecture de ' + f.name + '…');
      try {
        const { text, pages } = await NB.readFile(f);
        if (text.replace(/\[page \d+\]|\s/g, '').length < 50) { toast('Ce PDF ne contient pas de texte (c’est une image scannée).'); continue; }
        await NB.Sources.put({ id: crypto.randomUUID(), name: f.name.replace(/\.(pdf|txt|md)$/i, ''), text, pages, on: true, added: Date.now() });
        toast(f.name + ' ajouté ✓');
      } catch (e) { toast('Impossible de lire ' + f.name); console.error(e); }
    }
    sources();
  };
  $('#file').onchange = (e) => add([...e.target.files]);
  const drop = $('#drop');
  drop.ondragover = (e) => { e.preventDefault(); drop.classList.add('over'); };
  drop.ondragleave = () => drop.classList.remove('over');
  drop.ondrop = (e) => { e.preventDefault(); drop.classList.remove('over'); add([...e.dataTransfer.files]); };
  drop.onkeydown = (e) => (e.key === 'Enter' || e.key === ' ') && $('#file').click();
  $('#padd').onclick = async () => {
    const t = $('#ptext').value.trim(); if (t.length < 50) return toast('Colle au moins quelques phrases.');
    await NB.Sources.put({ id: crypto.randomUUID(), name: $('#pname').value.trim() || 'Notes', text: t, pages: 0, on: true, added: Date.now() });
    toast('Notes ajoutées ✓'); sources();
  };
  $('#ksave').onclick = async () => {
    const key = $('#key').value.trim(); if (!key) return toast('Colle d’abord ta clé.');
    $('#kmsg').textContent = 'Test de la clé…';
    try { const model = await NB.pickModel(key); NB.Settings.set({ key, model }); $('#kmsg').textContent = 'Clé valide ✓ Modèle : ' + model; toast('Assistant IA activé ✓'); }
    catch (e) { $('#kmsg').textContent = '⚠️ ' + e.message; }
  };
  const kd = $('#kdel'); if (kd) kd.onclick = () => { localStorage.removeItem('forge_ai'); sources(); };
}

// ---------- Routeur ----------
function route() {
  cleanup.forEach((f) => typeof f === 'function' && f()); cleanup = [];
  if ('speechSynthesis' in window) speechSynthesis.cancel();
  const [path, qs] = location.hash.slice(1).split('?');
  const parts = (path || '/').split('/').filter(Boolean);
  const tab = parts[0] === 'c' || !parts[0] ? 'home' : parts[0];
  document.querySelectorAll('.tabs a').forEach((a) => a.classList.toggle('on', a.dataset.tab === tab));
  $('#back').hidden = parts[0] !== 'c';
  const st = P.streak(); $('#streak').textContent = st ? `🔥 ${st}` : '';
  if (parts[0] === 'c') lesson(parts[1]);
  else if (parts[0] === 'ask') ask(new URLSearchParams(qs).get('q'));
  else if (parts[0] === 'review') review();
  else if (parts[0] === 'sources') sources();
  else home();
  window.scrollTo(0, 0);
}
$('#back').onclick = () => history.length > 1 ? history.back() : (location.hash = '#/');
addEventListener('hashchange', route);
route();

// ---------- Hors ligne (PWA) ----------
if ('serviceWorker' in navigator && !navigator.webdriver) navigator.serviceWorker.register('sw.js');
