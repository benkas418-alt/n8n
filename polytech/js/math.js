// Formules écrites comme sur papier, partout dans l'application.
// Les cours courts (content.js) écrivent leurs formules en texte (« Q = m·cv·ΔT », « T₂/T₁ = (p₂/p₁)^((γ−1)/γ) ») :
// mathify() repère ces passages et les fait dessiner par KaTeX (chargé dans index.html). Le texte entre $…$ est déjà du LaTeX.

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const tex = (t, display = false) => {
  if (!window.katex) return esc(t);
  try { return window.katex.renderToString(t, { displayMode: display, throwOnError: false, output: 'html' }); } catch { return esc(t); }
};

const SUB = { '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4', '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9', 'ₐ': 'a', 'ₑ': 'e', 'ₒ': 'o', 'ₓ': 'x', 'ᵢ': 'i', 'ⱼ': 'j', 'ₙ': 'n', 'ₜ': 't', 'ₛ': 's', 'ₚ': 'p', 'ₘ': 'm', 'ₖ': 'k' };
const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', 'ⁿ': 'n', '⁺': '+', '⁻': '-', 'ᵗ': 't', 'ˣ': 'x' };
const SUBC = Object.keys(SUB).join(''), SUPC = Object.keys(SUP).join('');
// Noms de grandeurs de plusieurs lettres, et mots qui restent droits.
const VARS = { cp: 'c_p', cv: 'c_v', cn: 'c_n', Cp: 'C_p', Cv: 'C_v', Ea: 'E_a', ηs: '\\eta_s', ηp: '\\eta_p', Re: '\\mathrm{Re}', pH: '\\mathrm{pH}', COP: '\\mathrm{COP}', PCI: '\\mathrm{PCI}', EQM: '\\mathrm{EQM}', VAN: '\\mathrm{VAN}' };
const FUNCS = ['ln', 'log', 'exp', 'sin', 'cos', 'tan'];
const WORDS = ['cte', 'max', 'min', 'app', 'kg', 'mol', 'kmol', 'kJ', 'MJ', 'J', 'K', 'Pa', 'kPa', 'MPa', 'bar', 'kW', 'W', 'm', 's', 'h'];
const GREEK = 'αβγδεζηθικλμνξπρστυφχψωΔΣΩΦΓΛΠ';
const GK = Object.fromEntries([...GREEK].map((c, i) => [c, '\\' + 'alpha beta gamma delta varepsilon zeta eta theta iota kappa lambda mu nu xi pi rho sigma tau upsilon varphi chi psi omega Delta Sigma Omega Phi Gamma Lambda Pi'.split(' ')[i]]));

// Un « jeton mathématique » : nombre, lettre seule, grandeur connue, fonction, opérateur, parenthèse, indice ou exposant.
const NL = '(?![A-Za-zà-ÿ])';
const ATOM = new RegExp(`^(?:\\d+(?:[ \\u202f]\\d{3})*(?:,\\d+)?|[A-Za-z](?:_[A-Za-z0-9]+)?${NL}|[${GREEK}]|(?:${Object.keys(VARS).join('|')}|${FUNCS.join('|')}|cte)${NL}|[=≈≤≥<>+−\\-·×/^()\\[\\]½√*'’°]|[${SUBC}${SUPC}]+)`);
const STRONG = /[=≈≤≥<>·×^√]/;

function tokens(s) {
  const out = []; let i = 0;
  while (i < s.length) {
    const m = s.slice(i).match(ATOM);
    if (!m) return null;
    out.push(m[0]); i += m[0].length;
    if (s[i] === ' ') { out.push(' '); i++; }
  }
  return out;
}

// Texte → LaTeX, pour un passage déjà reconnu comme formule.
export function toTex(f) {
  let s = f.trim();
  s = s.replace(/√\(([^()]*(?:\([^()]*\)[^()]*)*)\)/g, '\\sqrt{$1}').replace(/√\[([^\]]*)\]/g, '\\sqrt{$1}').replace(/√(\w+)/g, '\\sqrt{$1}');
  // Exposants : ^(…) (une paire de parenthèses imbriquée au plus), ^nombre, ^lettre
  s = s.replace(/\^\(((?:[^()]|\([^()]*\))*)\)/g, '^{$1}').replace(/\^(−?\d+(?:,\d+)?)/g, '^{$1}').replace(new RegExp(`\\^([A-Za-z${GREEK}])`, 'g'), '^{$1}');
  s = s.replace(new RegExp(`[${SUBC}]+`, 'g'), (m) => `_{${[...m].map((c) => SUB[c]).join('')}}`);
  s = s.replace(new RegExp(`[${SUPC}]+`, 'g'), (m) => `^{${[...m].map((c) => SUP[c]).join('')}}`);
  s = s.replace(/_([A-Za-z0-9]{2,})/g, '_{$1}');
  s = s.replace(new RegExp(`\\b(${Object.keys(VARS).filter((k) => /^[A-Za-z]+$/.test(k)).join('|')})\\b`, 'g'), (m) => VARS[m]).replace(/ηs/g, '\\eta_s').replace(/ηp/g, '\\eta_p');
  s = s.replace(new RegExp(`\\b(${FUNCS.join('|')})\\b`, 'g'), '\\$1 ').replace(/\bcte\b/g, '\\text{cte}');
  s = s.replace(/(\d),(\d)/g, '$1{,}$2').replace(/(\d)[ \u202f](\d{3})/g, '$1\\,$2');
  s = s.replace(/·/g, '\\cdot ').replace(/×/g, '\\times ').replace(/−/g, '-').replace(/≈/g, '\\approx ').replace(/≤/g, '\\le ').replace(/≥/g, '\\ge ').replace(/½/g, '\\tfrac{1}{2}').replace(/[’']/g, "'").replace(/°/g, '^\\circ ');
  s = s.replace(new RegExp(`[${GREEK}]`, 'g'), (c) => GK[c] + ' ');
  return s;
}

// Découpe un texte en morceaux « texte » et « formule ».
export function spans(text) {
  const words = text.split(/(\s+)/), out = [];
  let cur = [], txt = '';
  const flushMath = () => {
    if (!cur.length) return;
    // retire la ponctuation de fin (point, virgule, deux-points) qui appartient à la phrase
    let f = cur.join('').trim(), tail = '';
    const m = f.match(/([.,;:!?]+)$/); if (m && !/\d,$/.test(f)) { tail = m[1]; f = f.slice(0, -m[1].length); }
    const open = (f.match(/\(/g) || []).length, close = (f.match(/\)/g) || []).length;
    if (close > open && f.endsWith(')')) { tail = ')' + tail; f = f.slice(0, -1); }
    const op = f.match(/[\s=≈≤≥<>+−·×/]+$/); if (op) { tail = op[0] + tail; f = f.slice(0, -op[0].length); }
    if (open > close && f.startsWith('(')) { txt += '('; f = f.slice(1); }
    if (STRONG.test(f) && f.length > 1 && tokens(f.replace(/\s+/g, ' '))) { if (txt) out.push({ t: txt }); txt = ''; out.push({ m: f }); txt += tail; }
    else txt += cur.join('') + '';
    cur = [];
  };
  for (const w of words) {
    if (/^\s+$/.test(w)) { if (cur.length) cur.push(' '); else txt += w; continue; }
    const bare = w.replace(/[.,;:!?]+$/, '');
    const isMath = bare && tokens(bare) && !(WORDS.includes(bare) && !cur.length && !/[=]/.test(w)) && !/^(à|a|y|l|d|du|de|le|la|un|et|ou|en)$/i.test(bare);
    if (isMath) { cur.push(w); if (/[.;:!?]$/.test(w) || (/,$/.test(w) && !/\d,$/.test(w))) flushMath(); }
    else { if (cur.length) { while (cur.length && cur[cur.length - 1] === ' ') cur.pop(); flushMath(); txt += ' '; } txt += w; }
  }
  while (cur.length && cur[cur.length - 1] === ' ') cur.pop();
  flushMath(); if (txt) out.push({ t: txt });
  return out;
}

// Texte → HTML avec les formules dessinées. Gère aussi $…$, $$…$$ et **gras**.
export function mathify(text) {
  return String(text ?? '').split(/(\$\$[^$]+\$\$|\$[^$]+\$)/g).map((part) => {
    if (part.startsWith('$$')) return `<span class="eqb">${tex(part.slice(2, -2), true)}</span>`;
    if (part.startsWith('$') && part.length > 1) return tex(part.slice(1, -1));
    return spans(part).map((x) => x.m ? tex(toTex(x.m)) : esc(x.t).replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')).join('');
  }).join('').replace(/ {2,}/g, ' ');
}
// Version sans HTML (lecture à voix haute, recherche) : retire les $ du LaTeX.
export const plainMath = (t) => String(t ?? '').replace(/\$\$?([^$]+)\$\$?/g, '$1');

// Une formule en ligne trop large pour l'écran passe sur sa propre ligne, qui défile de côté.
export function fitMath(root) {
  root.querySelectorAll('.katex').forEach((k) => {
    if (k.closest('.katex-display, .eqb')) return;
    const box = k.closest('p, li, legend, td, th, summary, button, dd'); if (!box) return;
    k.classList.toggle('wide', k.getBoundingClientRect().width > box.clientWidth - 4);
  });
}
