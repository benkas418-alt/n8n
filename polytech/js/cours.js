// Cours complets : un texte balisé par cours (js/cours/<id>.js), lu ici et affiché chapitre par chapitre.
// Balises : "# " chapitre, "## " section, $…$ et $$…$$ formules (KaTeX), **gras**,
// ::def Terme | texte · ::note texte · ::retiens texte · ::demo Titre … ::end
// ::ex Énoncé | source … "- étape" … "= réponse" … ::end · ::q Question | a | *b | c | explication
// ::table … "| a | b |" … ::end · ::viz nom Légende (schéma interactif) · lignes "- " = liste.

const loaded = {};
let katexReady = null;

function loadScript(src) {
  return new Promise((ok, ko) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = ko; document.head.appendChild(s); });
}
function loadKatex() {
  if (!katexReady) {
    const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'vendor/katex/katex.min.css'; document.head.appendChild(l);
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
    if (l.startsWith('# ')) { flush(); ch = { t: l.slice(2), intro: [], sections: [] }; chapters.push(ch); sec = null; continue; }
    if (!ch) continue;
    if (l.startsWith('## ')) { flush(); sec = { t: l.slice(3), blocks: [] }; ch.sections.push(sec); continue; }
    if (l.startsWith('$$')) { flush(); let e = l; while (!e.endsWith('$$') || e === '$$') e += ' ' + lines[++i].trim(); target().push({ k: 'eq', t: e.slice(2, -2).trim() }); continue; }
    if (l.startsWith('::')) {
      flush();
      const [tag, ...rest] = l.slice(2).split(' '), arg = rest.join(' ');
      if (tag === 'def') { const [a, ...b] = arg.split(' | '); target().push({ k: 'def', a, t: b.join(' | ') }); continue; }
      if (tag === 'viz') { target().push({ k: 'viz', t: arg.split(' ')[0], cap: arg.split(' ').slice(1).join(' ') }); continue; }
      if (tag === 'note' || tag === 'retiens') { target().push({ k: tag, t: arg }); continue; }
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
export const slug = (i) => `s${i + 1}`;
export function chapterHTML(ch) {
  let n = 0; const exs = [];
  const render = (bs) => bs.map((b) => { if (b.k === 'ex') exs.push(b); return block(b, b.k === 'ex' ? n++ : 0); }).join('');
  const html = `${render(ch.intro)}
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
    b.classList.add(+b.dataset.j === r ? 'ok' : 'ko'); f.querySelectorAll('.choices button')[r].classList.add('ok'); f.querySelector('.expl').hidden = false; fitMath(f.querySelector('.expl'));
  }));
  fitMath(root);
  root.querySelectorAll('.toc a').forEach((a) => a.onclick = (e) => { e.preventDefault(); root.querySelector('#' + a.dataset.to)?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); });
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
const allBlocks = (ch) => [...ch.intro, ...ch.sections.flatMap((s) => s.blocks)];
export function chapterWords(ch) { return plain(allBlocks(ch)).split(/\s+/).length; }
export function chapterCounts(ch) {
  const b = allBlocks(ch), n = (k) => b.filter((x) => x.k === k).length, ex = n('ex'), de = n('demo');
  return [ex && `${ex} exercice${ex > 1 ? 's' : ''} corrigé${ex > 1 ? 's' : ''}`, de && `${de} démonstration${de > 1 ? 's' : ''}`].filter(Boolean).join(' · ') || `${ch.sections.length} sections`;
}

// Texte brut de chaque section, pour la recherche de l'onglet Demander.
const plain = (bs) => bs.map((b) => b.t ? (b.a ? b.a + ' : ' : '') + b.t : b.items ? b.items.join(' ') : b.k === 'ex' ? `Exercice : ${b.q} ${b.pas.join(' ')} Réponse : ${b.r}` : b.k === 'demo' ? b.steps.join(' ') : b.k === 'table' ? [b.head, ...b.rows].map((r) => r.join(' ; ')).join('\n') : '').join('\n');
export async function allChunks() {
  const out = [];
  for (const c of (window.FORGE_COURSES || []).filter((x) => x.cours)) {
    const chs = await load(c.id).catch(() => []);
    chs.forEach((ch, k) => ch.sections.forEach((s) => out.push({ src: `Cours · ${c.titre} · ${ch.t}`, lesson: c.id, chap: k, text: `${s.t}. ${plain(s.blocks)}` })));
  }
  return out;
}
