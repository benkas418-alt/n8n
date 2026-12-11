// Cours complets : un texte balisé par cours (js/cours/<id>.js), lu ici et affiché chapitre par chapitre.
// Balises : "# " chapitre, "## " section, $…$ et $$…$$ formules (KaTeX), **gras**,
// ::def Terme | texte · ::note texte · ::retiens texte · ::demo Titre … ::end
// ::ex Énoncé | source … "- étape" … "= réponse" … ::end · ::q Question | a | *b | c | explication
// ::table … "| a | b |" … ::end · ::viz nom Légende (schéma interactif) · lignes "- " = liste.
// ::type Titre | exercices du recueil … ::fin : un type de problème (lignes demande:, sens:, loi:, etape:, piege:, et des ::ex).
// ::reco Énoncé | a | *b | c | explication : « quel type de problème ? », repris dans l'entraînement mélangé.

const loaded = {};
let katexReady = null;

function loadScript(src) {
  return new Promise((ok, ko) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = ko; document.head.appendChild(s); });
}
function loadKatex() {
  if (!katexReady) {
    if (!document.querySelector('link[href$="katex.min.css"]')) { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'vendor/katex/katex.min.css'; document.head.appendChild(l); }
    katexReady = window.katex ? Promise.resolve() : loadScript('vendor/katex/katex.min.js');
  }
  return katexReady;
}
export async function load(id) {
  if (!loaded[id]) loaded[id] = (async () => {
    window.FORGE_COURS = window.FORGE_COURS || {};
    if (!window.FORGE_COURS[id]) await loadScript(`js/cours/${id}.js`);
    return parse(window.FORGE_COURS[id]);
  })();
  return loaded[id];
}

// ---------- Lecture du texte balisé ----------
export function parse(src) {
  const chapters = []; let ch = null, sec = null, para = [], list = null;
  const lines = src.replace(/\r/g, '').split('\n');
  const target = () => (sec ? sec.blocks : ch.intro);
  const flush = () => {
    if (para.length) { target().push({ k: 'p', t: para.join(' ') }); para = []; }
    if (list) { target().push({ k: 'list', items: list }); list = null; }
  };
  for (let i = 0; i < lines.length; i++) {
    const raw = lines[i], l = raw.trim();
    if (!l) { flush(); continue; }
    if (l.startsWith('# ')) { flush(); ch = { t: l.slice(2), intro: [], sections: [], types: [], reco: [] }; chapters.push(ch); sec = null; continue; }
    if (!ch) continue;
    if (l.startsWith('## ')) { flush(); sec = { t: l.slice(3), blocks: [] }; ch.sections.push(sec); continue; }
    if (l.startsWith('$$')) { flush(); let e = l; while (!e.endsWith('$$') || e === '$$') e += ' ' + lines[++i].trim(); target().push({ k: 'eq', t: e.slice(2, -2).trim() }); continue; }
    if (l.startsWith('::')) {
      flush();
      const [tag, ...rest] = l.slice(2).split(' '), arg = rest.join(' ');
      if (tag === 'def') { const [a, ...b] = arg.split(' | '); target().push({ k: 'def', a, t: b.join(' | ') }); continue; }
      if (tag === 'viz') { target().push({ k: 'viz', t: arg.split(' ')[0], cap: arg.split(' ').slice(1).join(' ') }); continue; }
      if (tag === 'note' || tag === 'retiens') { target().push({ k: tag, t: arg }); continue; }
      if (tag === 'type') { const body = []; while (i + 1 < lines.length && lines[i + 1].trim() !== '::fin') body.push(lines[++i].trim()); i++; ch.types.push(ptype(arg, body)); continue; }
      if (tag === 'reco') { const parts = arg.split(' | '); const q = parts.shift(), e = parts.pop(); ch.reco.push({ k: 'q', q, c: parts.map((x) => x.replace(/^\*/, '')), r: parts.findIndex((x) => x.startsWith('*')), e }); continue; }
      if (tag === 'q') { const parts = arg.split(' | '); const q = parts.shift(), e = parts.pop(); target().push({ k: 'q', q, c: parts.map((x) => x.replace(/^\*/, '')), r: parts.findIndex((x) => x.startsWith('*')), e }); continue; }
      if (tag === 'demo' || tag === 'ex' || tag === 'table') {
        const body = []; while (i + 1 < lines.length && lines[i + 1].trim() !== '::end') body.push(lines[++i].trim()); i++;
        if (tag === 'demo') target().push({ k: 'demo', t: arg || 'Démonstration', steps: join(body) });
        else if (tag === 'table') { const rows = body.filter(Boolean).map((r) => r.replace(/^\||\|$/g, '').split('|').map((x) => x.trim())); target().push({ k: 'table', head: rows[0], rows: rows.slice(1) }); }
        else { const [q, s] = arg.split(' | '); target().push({ k: 'ex', q, src: s || '', pas: join(body.filter((x) => x.startsWith('- ')).map((x) => x.slice(2))), r: body.filter((x) => x.startsWith('= ')).map((x) => x.slice(2)).join(' ') }); }
        continue;
      }
    }
    if (l.startsWith('- ')) { if (para.length) flush(); (list = list || []).push(l.slice(2)); continue; }
    if (list) flush();
    para.push(l);
  }
  flush();
  return chapters;
}
// Un type de problème : ce qu'on demande, ce que ça veut dire, la loi, la méthode, les pièges, des exercices résolus.
function ptype(arg, body) {
  const [t, src] = arg.split(' | '), T = { k: 'type', t, src: src || '', demande: [], sens: [], loi: [], etape: [], piege: [], exs: [] };
  for (let j = 0; j < body.length; j++) {
    const l = body[j];
    if (l.startsWith('::ex ')) {
      const ex = []; while (j + 1 < body.length && body[j + 1] !== '::end') ex.push(body[++j]); j++;
      const [q, s] = l.slice(5).split(' | ');
      T.exs.push({ k: 'ex', q, src: s || '', pas: join(ex.filter((x) => x.startsWith('- ')).map((x) => x.slice(2))), r: ex.filter((x) => x.startsWith('= ')).map((x) => x.slice(2)).join(' ') });
      continue;
    }
    const m = l.match(/^(demande|sens|loi|etape|piege): (.*)$/); if (m) T[m[1]].push(m[2]);
  }
  return T;
}
// Une ligne "$$…$$" seule dans une démonstration s'attache à l'étape qui la précède.
function join(lines) {
  const out = [];
  for (const x of lines.filter(Boolean)) { if (x.startsWith('$$') && out.length) out[out.length - 1] += ' ' + x; else out.push(x); }
  return out;
}

// ---------- Affichage ----------
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const tex = (t, display) => { try { return window.katex.renderToString(t, { displayMode: display, throwOnError: false, output: 'html' }); } catch { return esc(t); } };
export function inline(s) {
  return String(s).split(/(\$\$[^$]+\$\$|\$[^$]+\$)/g).map((part) => {
    if (part.startsWith('$$')) return `<span class="eqb">${tex(part.slice(2, -2), true)}</span>`;
    if (part.startsWith('$') && part.length > 1) return tex(part.slice(1, -1), false);
    return esc(part).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  }).join('');
}
function block(b, n) {
  switch (b.k) {
    case 'p': return `<p>${inline(b.t)}</p>`;
    case 'list': return `<ul class="cl">${b.items.map((x) => `<li>${inline(x)}</li>`).join('')}</ul>`;
    case 'eq': return `<div class="eq">${tex(b.t, true)}</div>`;
    case 'def': return `<p class="def"><strong>${inline(b.a)}</strong> — ${inline(b.t)}</p>`;
    case 'note': return `<p class="callout warn-c"><strong>Attention.</strong> ${inline(b.t)}</p>`;
    case 'retiens': return `<p class="callout"><strong>À retenir.</strong> ${inline(b.t)}</p>`;
    case 'demo': return `<details class="demo"><summary>${inline(b.t)}</summary><ol>${b.steps.map((s) => `<li>${inline(s)}</li>`).join('')}</ol></details>`;
    case 'table': return `<div class="tw"><table class="ct"><thead><tr>${b.head.map((h) => `<th scope="col">${inline(h)}</th>`).join('')}</tr></thead><tbody>${b.rows.map((r) => `<tr>${r.map((c) => `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
    case 'ex': return `<div class="cex" data-n="${n}"><p class="kicker">Exercice résolu${b.src ? ' · ' + esc(b.src) : ''}</p><p class="q">${inline(b.q)}</p><p class="muted">Cherche d’abord sur papier, puis découvre la solution ligne par ligne.</p><ol class="pas"></ol><p class="answer" hidden>${inline(b.r)}</p><button type="button" class="btn-quiet step">Voir la première étape</button></div>`;
    case 'viz': return `<figure class="cviz" data-v="${esc(b.t)}">${b.cap ? `<figcaption>${inline(b.cap)}</figcaption>` : ''}</figure>`;
    case 'q': return `<fieldset class="cq" data-r="${b.r}"><legend>Vérifie : ${inline(b.q)}</legend><div class="choices">${b.c.map((x, j) => `<button type="button" data-j="${j}">${inline(x)}</button>`).join('')}</div><p class="expl" hidden>${inline(b.e)}</p></fieldset>`;
  }
  return '';
}
const ROWS = [['demande', 'On te demande'], ['sens', 'Ce que ça veut dire'], ['loi', 'Ce que tu utilises'], ['etape', 'La méthode'], ['piege', 'Attention']];
function typeCard(T, i, total, exHTML) {
  const dd = (k, xs) => k === 'etape' ? `<ol class="pt-steps">${xs.map((x) => `<li>${inline(x)}</li>`).join('')}</ol>` : k === 'piege' ? `<ul>${xs.map((x) => `<li>${inline(x)}</li>`).join('')}</ul>` : xs.map((x) => `<p>${inline(x)}</p>`).join('');
  return `<section class="ptype" id="t${i + 1}"><h3><span class="pt-n">${i + 1}</span>${inline(T.t)}</h3>
    <dl class="pt">${ROWS.filter(([k]) => T[k].length).map(([k, n]) => `<div class="r r-${k}"><dt>${n}</dt><dd>${dd(k, T[k])}</dd></div>`).join('')}</dl>
    ${exHTML}${T.src ? `<p class="pt-src">${inline(T.src)}</p>` : ''}</section>`;
}
export const slug = (i) => `s${i + 1}`;
export function chapterHTML(ch) {
  let n = 0; const exs = [];
  const render = (bs) => bs.map((b) => { if (b.k === 'ex') exs.push(b); return block(b, b.k === 'ex' ? n++ : 0); }).join('');
  const types = ch.types || [], reco = ch.reco || [];
  const tHTML = types.length ? `<section class="ptypes" aria-labelledby="pt-h"><h2 id="pt-h">Les problèmes de ce chapitre</h2>
    <p class="lead-s">${types.length} type${types.length > 1 ? 's' : ''} de problème${types.length > 1 ? 's' : ''}. Pour chacun : ce qu’on te demande, la loi à utiliser, la méthode, les pièges, puis un exercice résolu.</p>
    ${types.length > 1 ? `<ol class="pt-list">${types.map((T, i) => `<li><a href="#" data-to="t${i + 1}">${inline(T.t)}</a></li>`).join('')}</ol>` : ''}
    ${types.map((T, i) => typeCard(T, i, types.length, render(T.exs))).join('')}
    ${reco.length ? `<section class="reco"><h3>Reconnais le type</h3><p class="muted">Avant de calculer, il faut savoir quel type de problème on a devant soi.</p>${render(reco)}</section>` : ''}</section>
    <h2 class="part">Le cours : d’où viennent ces lois</h2>` : '';
  const html = `${render(ch.intro)}${tHTML}
    ${ch.sections.length > 2 ? `<nav class="toc" aria-label="Sections du chapitre"><p class="kicker">Dans ce chapitre</p><ol>${ch.sections.map((s, i) => `<li><a href="#" data-to="${slug(i)}">${inline(s.t)}</a></li>`).join('')}</ol></nav>` : ''}
    ${ch.sections.map((s, i) => `<section class="csec" id="${slug(i)}"><h2>${inline(s.t)}</h2>${render(s.blocks)}</section>`).join('')}`;
  return { html, exs };
}
// Rend vivants les exercices (étape par étape) et les questions de vérification.
export function bind(root, exs) {
  root.querySelectorAll('.cex').forEach((box) => {
    const ex = exs[+box.dataset.n]; let i = 0; const ol = box.querySelector('.pas'), btn = box.querySelector('.step');
    btn.onclick = () => {
      if (i < ex.pas.length) { ol.insertAdjacentHTML('beforeend', `<li>${inline(ex.pas[i])}</li>`); fitMath(ol.lastElementChild); i++; btn.textContent = i < ex.pas.length ? 'Étape suivante' : 'Voir la réponse'; }
      else { box.querySelector('.answer').hidden = false; fitMath(box.querySelector('.answer')); btn.remove(); }
    };
  });
  root.querySelectorAll('.cq').forEach((f) => f.querySelectorAll('.choices button').forEach((b) => b.onclick = () => {
    if (f.dataset.done) return; f.dataset.done = 1; const r = +f.dataset.r;
    b.classList.add(+b.dataset.j === r ? 'ok' : 'ko'); f.querySelectorAll('.choices button')[r].classList.add('ok'); f.querySelector('.expl').hidden = false; fitMath(f.querySelector('.expl')); f.parentElement.querySelector('.reco-link')?.removeAttribute('hidden');
  }));
  fitMath(root);
  root.querySelectorAll('.toc a, .pt-list a').forEach((a) => a.onclick = (e) => { e.preventDefault(); root.querySelector('#' + a.dataset.to)?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); });
}
// Une formule en ligne trop large pour l'écran passe sur sa propre ligne, qui défile de côté.
export function fitMath(root) {
  root.querySelectorAll('.katex').forEach((k) => {
    if (k.closest('.katex-display, .eqb')) return;
    const box = k.closest('p, li, legend, td, th, summary, button'); if (!box) return;
    k.classList.toggle('wide', k.getBoundingClientRect().width > box.clientWidth - 4);
  });
}
export { loadKatex };
// Pour la table des matières : longueur et contenu de chaque chapitre.
const typeText = (T) => ({ k: 'p', t: [T.t, ...T.demande, ...T.sens, ...T.loi, ...T.etape, ...T.piege].join(' ') });
const allBlocks = (ch) => [...ch.intro, ...(ch.types || []).flatMap((T) => [typeText(T), ...T.exs]), ...ch.sections.flatMap((s) => s.blocks)];
export function chapterWords(ch) { return plain(allBlocks(ch)).split(/\s+/).length; }
export function chapterCounts(ch) {
  const b = allBlocks(ch), n = (k) => b.filter((x) => x.k === k).length, ex = n('ex'), de = n('demo');
  const ty = (ch.types || []).length;
  return [ty && `${ty} type${ty > 1 ? 's' : ''} de problème${ty > 1 ? 's' : ''}`, ex && `${ex} exercice${ex > 1 ? 's' : ''} corrigé${ex > 1 ? 's' : ''}`, de && `${de} démonstration${de > 1 ? 's' : ''}`].filter(Boolean).join(' · ') || `${ch.sections.length} sections`;
}

// Texte brut de chaque section, pour la recherche de l'onglet Demander.
const plain = (bs) => bs.map((b) => b.t ? (b.a ? b.a + ' : ' : '') + b.t : b.items ? b.items.join(' ') : b.k === 'ex' ? `Exercice : ${b.q} ${b.pas.join(' ')} Réponse : ${b.r}` : b.k === 'demo' ? b.steps.join(' ') : b.k === 'table' ? [b.head, ...b.rows].map((r) => r.join(' ; ')).join('\n') : '').join('\n');
export async function allChunks() {
  const out = [];
  for (const c of (window.FORGE_COURSES || []).filter((x) => x.cours)) {
    const chs = await load(c.id).catch(() => []);
    chs.forEach((ch, k) => {
      (ch.types || []).forEach((T) => out.push({ src: `Cours · ${c.titre} · ${ch.t} · type de problème`, lesson: c.id, chap: k, text: `${T.t}. ${plain([typeText(T), ...T.exs])}` }));
      ch.sections.forEach((s) => out.push({ src: `Cours · ${c.titre} · ${ch.t}`, lesson: c.id, chap: k, text: `${s.t}. ${plain(s.blocks)}` }));
    });
  }
  return out;
}

// Entraînement mélangé : toutes les questions « quel type ? » du cours, dans le désordre.
export async function recoAll(id) {
  const chs = await load(id), out = [];
  chs.forEach((ch, k) => (ch.reco || []).forEach((q) => out.push({ ...q, chap: k, cht: ch.t })));
  for (let i = out.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [out[i], out[j]] = [out[j], out[i]]; }
  return out;
}
export function recoHTML(list, id) {
  return list.map((q) => `<div class="reco-q">${block(q, 0).replace('<legend>Vérifie : ', '<legend>')}<p class="reco-link" hidden><a href="#/cours/${id}/${q.chap}">Revoir le chapitre : ${inline(q.cht)}</a></p></div>`).join('');
}
