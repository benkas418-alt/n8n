// "Carnet" façon NotebookLM : tes sources (PDF, texte), recherche locale, réponses de l'IA citées.
(function () {
  // ---------- Stockage (IndexedDB) ----------
  const DB = 'forge', STORE = 'sources';
  const open = () => new Promise((ok, ko) => {
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => r.result.createObjectStore(STORE, { keyPath: 'id' });
    r.onsuccess = () => ok(r.result); r.onerror = () => ko(r.error);
  });
  async function tx(mode, fn) {
    const db = await open();
    return new Promise((ok, ko) => {
      const t = db.transaction(STORE, mode); const s = t.objectStore(STORE); const r = fn(s);
      t.oncomplete = () => ok(r && r.result); t.onerror = () => ko(t.error);
    });
  }
  const Sources = {
    all: () => tx('readonly', (s) => s.getAll()),
    put: (src) => tx('readwrite', (s) => s.put(src)),
    del: (id) => tx('readwrite', (s) => s.delete(id))
  };

  // ---------- Lecture des fichiers ----------
  async function readFile(file) {
    if (/\.pdf$/i.test(file.name) || file.type === 'application/pdf') {
      const pdfjs = await import('../vendor/pdfjs/pdf.min.mjs');
      pdfjs.GlobalWorkerOptions.workerSrc = new URL('../vendor/pdfjs/pdf.worker.min.mjs', import.meta.url).href;
      const doc = await pdfjs.getDocument({ data: await file.arrayBuffer() }).promise;
      const pages = [];
      for (let i = 1; i <= doc.numPages; i++) {
        const c = await (await doc.getPage(i)).getTextContent();
        pages.push(c.items.map((it) => it.str + (it.hasEOL ? '\n' : ' ')).join(''));
      }
      return { text: pages.map((p, i) => `[page ${i + 1}]\n${p}`).join('\n\n'), pages: doc.numPages };
    }
    return { text: await file.text(), pages: 0 };
  }

  // ---------- Découpage et recherche (BM25) ----------
  const STOP = new Set('le la les un une des de du d l et ou a au aux en dans par pour sur avec sans que qui quoi est sont ce cette ces il elle on nous vous ils se sa son ses leur leurs pas plus ne y mais donc car comme tout tous fait faire etre avoir peut entre quand comment pourquoi quel quelle quels quelles c s n qu j me te moi toi'.split(' '));
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const tokens = (s) => norm(s).split(/[^a-z0-9₀-₉]+/).filter((w) => w.length > 1 && !STOP.has(w)).map((w) => w.length > 4 ? w.replace(/(es|s|x)$/, '') : w);

  function chunk(text, size = 900) {
    const paras = text.split(/\n\s*\n|(?=\[page \d+\])/).map((p) => p.trim()).filter(Boolean);
    const out = []; let cur = '', page = null;
    for (const p of paras) {
      const m = p.match(/^\[page (\d+)\]/); if (m) page = +m[1];
      if ((cur + p).length > size && cur) { out.push({ text: cur.trim(), page }); cur = ''; }
      if (p.length > size * 1.6) { for (let i = 0; i < p.length; i += size) out.push({ text: p.slice(i, i + size), page }); continue; }
      cur += p + '\n\n';
    }
    if (cur.trim()) out.push({ text: cur.trim(), page });
    return out;
  }

  function builtinChunks() {
    const out = [];
    for (const c of window.FORGE_COURSES) {
      out.push({ src: `Leçon · ${c.titre}`, lesson: c.id, text: c.resume });
      for (const e of c.etapes) out.push({ src: `Leçon · ${c.titre}`, lesson: c.id, text: `${e.t}. ${e.x}` });
      out.push({ src: `Leçon · ${c.titre}`, lesson: c.id, text: 'À retenir : ' + c.retenir.join(' ') + ' Formules : ' + c.formules.map((f) => `${f[0]} : ${f[1]}`).join(' ; ') });
      for (const [a, b] of c.cartes) out.push({ src: `Leçon · ${c.titre}`, lesson: c.id, text: `${a} : ${b}` });
    }
    return out;
  }

  class Index {
    constructor(chunks) {
      this.docs = chunks.map((c) => ({ ...c, tk: tokens(c.text) }));
      this.df = new Map(); let tot = 0;
      for (const d of this.docs) { tot += d.tk.length; for (const w of new Set(d.tk)) this.df.set(w, (this.df.get(w) || 0) + 1); }
      this.avg = tot / Math.max(1, this.docs.length);
    }
    search(q, k = 6) {
      const qt = [...new Set(tokens(q))]; const N = this.docs.length; const k1 = 1.4, b = 0.75;
      const scored = this.docs.map((d) => {
        let s = 0; const tf = new Map(); for (const w of d.tk) tf.set(w, (tf.get(w) || 0) + 1);
        for (const w of qt) {
          const f = tf.get(w); if (!f) continue;
          const idf = Math.log(1 + (N - this.df.get(w) + 0.5) / (this.df.get(w) + 0.5));
          s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * d.tk.length / this.avg));
        }
        return [s, d];
      }).filter((x) => x[0] > 0).sort((a, b) => b[0] - a[0]);
      return scored.slice(0, k).map((x) => x[1]);
    }
  }

  async function buildIndex(onlyMine) {
    const mine = (await Sources.all()).filter((s) => s.on !== false);
    const chunks = onlyMine ? [] : builtinChunks();
    // Les cours complets (js/cours/<id>.js) passent aussi dans la recherche.
    if (!onlyMine) { try { const CO = await import('./cours.js'); chunks.push(...await CO.allChunks()); } catch (e) { console.warn('cours complets non indexés', e); } }
    for (const s of mine) for (const c of chunk(s.text)) chunks.push({ src: s.name, page: c.page, text: c.text });
    return { index: new Index(chunks), count: mine.length };
  }

  // ---------- IA (Gemini, clé gardée sur l'appareil) ----------
  const Settings = {
    get: () => JSON.parse(localStorage.getItem('forge_ai') || '{}'),
    set: (v) => localStorage.setItem('forge_ai', JSON.stringify({ ...Settings.get(), ...v }))
  };
  const API = 'https://generativelanguage.googleapis.com/v1beta';
  async function pickModel(key) {
    const r = await fetch(`${API}/models?pageSize=200`, { headers: { 'x-goog-api-key': key } });
    if (!r.ok) throw new Error('Clé refusée (' + r.status + ').');
    const { models = [] } = await r.json();
    const ok = models.filter((m) => (m.supportedGenerationMethods || []).includes('generateContent') && /flash/.test(m.name) && !/image|tts|audio|live|thinking-exp/.test(m.name));
    ok.sort((a, b) => (/lite/.test(a.name) - /lite/.test(b.name)) || b.name.localeCompare(a.name, 'en', { numeric: true }));
    if (!ok.length) throw new Error('Aucun modèle « flash » disponible pour cette clé.');
    return ok[0].name.replace(/^models\//, '');
  }
  async function generate(system, prompt) {
    const st = Settings.get(); if (!st.key) throw new Error('NO_KEY');
    let model = st.model || 'gemini-2.5-flash';
    const call = (m) => fetch(`${API}/models/${m}:generateContent`, {
      method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': st.key },
      body: JSON.stringify({ systemInstruction: { parts: [{ text: system }] }, contents: [{ role: 'user', parts: [{ text: prompt }] }], generationConfig: { temperature: 0.3 } })
    });
    let r = await call(model);
    if (r.status === 404) { model = await pickModel(st.key); Settings.set({ model }); r = await call(model); }
    if (r.status === 429) throw new Error('Limite gratuite atteinte pour le moment. Réessaie dans une minute.');
    if (!r.ok) throw new Error('Erreur de l’IA (' + r.status + ').');
    const j = await r.json();
    return (j.candidates?.[0]?.content?.parts || []).map((p) => p.text || '').join('').trim();
  }

  const SYSTEM = `Tu es Forge, un professeur particulier pour un étudiant de la Faculté Polytechnique (Lubumbashi, RDC), option métallurgie.
Règles :
- Réponds en français simple, phrases courtes, comme à un ami intelligent qui découvre le sujet.
- Commence par l'idée principale en une ou deux phrases, puis explique pas à pas.
- Donne une image ou une comparaison de la vie courante quand cela aide.
- Pour un calcul, montre chaque étape avec les unités.
- Appuie-toi d'abord sur les EXTRAITS fournis et cite-les avec leur numéro entre crochets, par exemple [2].
- Si les extraits ne suffisent pas, dis-le clairement, puis complète avec tes connaissances en le signalant par « (hors de tes sources) ».
- N'invente jamais une valeur numérique, une norme ou une référence.
- Termine par une question courte pour vérifier que l'étudiant a compris.`;

  async function ask(question, mode = 'question') {
    const { index } = await buildIndex();
    const hits = index.search(question, 6);
    const ctx = hits.map((h, i) => `[${i + 1}] (${h.src}${h.page ? ', page ' + h.page : ''})\n${h.text}`).join('\n\n');
    const task = {
      question: `QUESTION : ${question}`,
      debutant: `Explique ce sujet à un débutant complet, avec une image de la vie courante, puis la version d'ingénieur : ${question}`,
      resume: `Fais un résumé structuré pour réviser (idées clés, formules, pièges d'examen) sur : ${question}`,
      quiz: `Crée 5 questions à choix multiples (4 choix, une seule bonne réponse, explication d'une ligne) pour tester : ${question}`
    }[mode];
    try {
      const text = await generate(SYSTEM, `EXTRAITS :\n${ctx || '(aucun extrait trouvé)'}\n\n${task}`);
      return { ai: true, text, hits };
    } catch (e) {
      if (e.message !== 'NO_KEY') return { ai: false, hits, error: e.message };
    }
    // Sans clé sur l'appareil : l'assistant du site (fonction serveur /api/ask), s'il existe.
    try {
      const r = await fetch('api/ask', {
        method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ mode, question: question.slice(0, 500), extracts: hits.map((h) => ({ src: h.src, page: h.page || 0, text: h.text.slice(0, 1500) })) })
      });
      if (r.status === 404 || r.status === 405 || r.status === 501) return { ai: false, hits };
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.text) return { ai: false, hits, error: j.error || 'L’assistant du site ne répond pas pour le moment.' };
      return { ai: true, text: j.text, hits };
    } catch { return { ai: false, hits }; }
  }

  window.ForgeNotebook = { Sources, readFile, chunk, tokens, Index, buildIndex, ask, Settings, pickModel, generate };
})();
