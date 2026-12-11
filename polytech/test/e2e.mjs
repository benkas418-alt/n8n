// Test de bout en bout : node test/e2e.mjs (sert le dossier sur le port 8791).
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const shots = process.env.SHOTS || '';
const srv = spawn('python3', ['-m', 'http.server', '8791', '--bind', '127.0.0.1'], { cwd: root, stdio: 'ignore' });
await new Promise((r) => setTimeout(r, 800));
const base = 'http://127.0.0.1:8791/';
let fails = 0; const ok = (c, m) => { console.log((c ? '✓ ' : '✗ ') + m); if (!c) fails++; };

// PDF minimal avec du texte, pour tester l'import.
function pdf(text) {
  const objs = ['<< /Type /Catalog /Pages 2 0 R >>', '<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
    '<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>', null,
    '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>'];
  const stream = `BT /F1 12 Tf 50 780 Td (${text}) Tj ET`;
  objs[3] = `<< /Length ${stream.length} >>\nstream\n${stream}\nendstream`;
  let out = '%PDF-1.4\n'; const off = [];
  objs.forEach((o, i) => { off.push(out.length); out += `${i + 1} 0 obj\n${o}\nendobj\n`; });
  const x = out.length; out += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + off.map((o) => String(o).padStart(10, '0') + ' 00000 n \n').join('');
  return out + `trailer\n<< /Size ${objs.length + 1} /Root 1 0 R >>\nstartxref\n${x}\n%%EOF\n`;
}

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 });
  const errors = []; page.on('pageerror', (e) => errors.push(e.message)); page.on('console', (m) => m.type() === 'error' && !/status of 50[01]|status of 404/.test(m.text()) && errors.push(m.text()));
  await page.goto(base); await page.waitForSelector('#pick');
  ok((await page.locator('#pick .pk').count()) === 17 && (await page.locator('#pick fieldset').count()) === 7, 'premier passage : choix parmi les 17 cours, par unité');
  ok(await page.isDisabled('#psave'), 'choix des cours : rien de coché, bouton bloqué');
  if (shots) await page.screenshot({ path: shots + '/0-choix.png', fullPage: true });
  for (const b of await page.locator('#pick input').all()) await b.check();
  await page.click('#psave'); await page.waitForSelector('.mine a');
  ok((await page.locator('.mine a').count()) === 17, 'accueil : les cours choisis');
  ok((await page.locator('.greet .btn').count()) === 1, 'accueil : une seule action principale');
  if (shots) await page.screenshot({ path: shots + '/1-accueil.png', fullPage: true });

  const C = await page.evaluate(() => window.FORGE_COURSES.map((c) => [c.id, c.cours ? null : c.viz]));
  for (const [id, viz] of C) {
    await page.goto(base + '#/c/' + id); await page.waitForSelector('h1');
    if (viz) { await page.waitForSelector('.viz canvas'); ok((await page.locator('.viz canvas').count()) >= 1, `cours ${id} : schéma ${viz}`); }
    else ok((await page.locator('.notions li').count()) >= 5, `cours ${id} : notions affichées`);
  }
  // Diagramme Fe-C : valeurs de manuel
  const r = await page.evaluate(() => { const F = window.ForgeViz.FeC; return [F.region(0.77, 700).d, F.region(0.4, 700).d, F.region(0.4, 900).n, F.region(1.2, 800).n, F.region(3, 1200).n, F.region(1, 1600).n]; });
  ok(r[0].includes('100 % perlite'), 'Fe-C : 0,77 % C sous 727 °C = perlite');
  ok(r[1].includes('≈ 51 % perlite'), 'Fe-C : 0,4 % C = 51 % perlite (règle des leviers)');
  ok(r[2] === 'Austénite γ', 'Fe-C : 0,4 % C à 900 °C = austénite');
  ok(r[3] === 'Austénite + cémentite', 'Fe-C : 1,2 % C à 800 °C = austénite + cémentite');
  ok(r[4] === 'Liquide + austénite', 'Fe-C : 3 % C à 1200 °C = liquide + austénite');
  ok(r[5] === 'Liquide', 'Fe-C : 1600 °C = liquide');

  // Page de cours : exemple résolu et quiz
  await page.goto(base + '#/c/electro'); await page.waitForSelector('.ws');
  for (let k = 0; k < 12 && await page.isVisible('.ws'); k++) await page.click('.ws');
  ok(await page.isVisible('.ex .answer'), 'exemple résolu : révélé étape par étape');
  const qs = page.locator('#quiz .q');
  for (let k = 0; k < await qs.count(); k++) await qs.nth(k).locator('.choices button').first().click();
  ok(await page.isVisible('#quiz .score'), 'quiz : score affiché à la fin');

  // Séance guidée complète (mode concentration)
  await page.goto(base + '#/s/fec'); await page.waitForSelector('.stage .choices');
  ok(!(await page.isVisible('.nav')), 'séance : navigation masquée (concentration)');
  ok((await page.textContent('.kicker')).includes('devine'), 'séance : commence par une question');
  if (shots) await page.screenshot({ path: shots + '/2-seance-question.png' });
  let guard = 0;
  while (guard++ < 40) {
    const kick = await page.textContent('.kicker');
    if (kick.includes('terminée')) break;
    if (await page.locator('.stage .choices button').count()) await page.locator('.stage .choices button').first().click();
    if (kick.includes('Rappel')) { await page.fill('#rec', 'perlite, ferrite, 727 °C'); await page.click('#cmp'); }
    if (kick.includes('Notion 2') && shots) await page.waitForTimeout(500), await page.screenshot({ path: shots + '/3-seance-notion.png' });
    if (kick.includes('Manipule') && shots) { await page.waitForTimeout(600); await page.screenshot({ path: shots + '/4-seance-schema.png' }); }
    await page.click('#nx');
  }
  ok((await page.textContent('.kicker')).includes('terminée'), 'séance : arrive au bilan');
  const p = await page.evaluate(() => JSON.parse(localStorage.forge_p));
  ok(p.c.fec.step === 4 && Object.keys(p.cards).length === 3, 'séance : progression et 3 cartes programmées');
  if (shots) await page.screenshot({ path: shots + '/5-seance-fin.png' });

  // Réviser : on avance les cartes à aujourd'hui
  await page.evaluate(() => { const p = JSON.parse(localStorage.forge_p); for (const k in p.cards) p.cards[k].due = 0; localStorage.forge_p = JSON.stringify(p); });
  await page.goto(base + '#/review'); await page.waitForSelector('.flash');
  await page.click('.flash'); await page.click('.grade .btn');
  ok((await page.textContent('#deck')).includes('2 sur 3'), 'révision : carte suivante');
  ok(await page.evaluate(() => Object.values(JSON.parse(localStorage.forge_p).cards).some((c) => c.box === 2)), 'révision : intervalle allongé après « Je savais »');

  // Accueil après étude
  await page.goto(base); await page.waitForSelector('.greet');
  ok((await page.textContent('#streak')).includes('1 jour'), 'série de jours affichée');

  // Thermodynamique : cours en chapitres, exemples du recueil, cycles moteurs
  await page.goto(base + '#/c/thermo'); await page.waitForSelector('.chap', { state: 'attached' });
  ok((await page.locator('dl.formulas .katex').count()) >= 10 && (await page.locator('.katex-error').count()) === 0, 'formules dessinées comme sur papier (KaTeX)');
  ok(!(await page.isVisible('.notions')), 'cours complet : la révision express est repliée');
  ok((await page.locator('.chap').count()) === 7 && (await page.locator('.panel.ex').count()) === 9, 'thermo : 7 chapitres et 9 exemples résolus');
  ok((await page.textContent('.panel.ex[data-k="4"]')).includes('Exercice 33'), 'thermo : exemple relié au numéro du recueil');
  await page.goto(base + '#/s/thermo/4'); await page.waitForSelector('.stage .choices');
  guard = 0; let cyc = '';
  while (guard++ < 30) {
    const kick = await page.textContent('.kicker');
    if (kick.includes('terminée')) break;
    if (kick.includes('Manipule')) { await page.waitForSelector('#sv .big'); cyc = await page.textContent('#sv .big'); if (shots) { await page.waitForTimeout(2700); await page.screenshot({ path: shots + '/7-cycles.png' }); } }
    if (await page.locator('.stage .choices button').count()) await page.locator('.stage .choices button').first().click();
    await page.click('#nx');
  }
  ok(cyc.includes('56,5'), 'thermo : schéma des cycles, Otto r = 8 donne 56,5 %');
  ok(await page.isVisible('a[href="#/s/thermo/5"]'), 'thermo : propose le chapitre suivant');
  const pt = await page.evaluate(() => JSON.parse(localStorage.forge_p));
  ok(pt.c.thermo.step === 17 && Object.keys(pt.cards).filter((k) => k.startsWith('thermo:')).length === 2, 'thermo : progression du chapitre et 2 cartes');

  // Demander sans clé (pas d'assistant du site sur ce serveur de test) : passages
  await page.goto(base + '#/ask'); await page.fill('#q', 'Pourquoi la perlite se forme à 727 °C ?'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .passage');
  ok((await page.textContent('.msg.bot')).includes('Diagrammes des phases'), 'Demander : passage du bon cours');

  // Mes cours : texte collé + PDF + cotes
  await page.goto(base + '#/sources'); await page.click('details.panel summary');
  await page.fill('#pname', 'Cours hydro'); await page.fill('#ptext', 'La lixiviation en tas du minerai oxyde de cobalt utilise du dioxyde de soufre comme reducteur pour dissoudre l heterogenite.');
  await page.click('#padd'); await page.waitForSelector('.src');
  const f = path.join(root, 'test', '_t.pdf'); writeFileSync(f, pdf('Le four a arc electrique fond la ferraille avec des electrodes en graphite.'));
  await page.setInputFiles('#file', f); await page.waitForFunction(() => document.querySelectorAll('.src').length === 2, null, { timeout: 15000 });
  ok(true, 'Mes cours : texte collé et PDF importés');
  await page.fill('#g-rheo', '4'); await page.click('#gsave');
  await page.goto(base); await page.waitForSelector('.greet');
  ok((await page.textContent('.greet h1')).toLowerCase().includes('rhéologie'), 'cotes : un cours faible passe en premier');
  ok((await page.locator('.mine .warn-text').count()) === 1, 'cotes : mention « prioritaire »');
  await page.goto(base + '#/ask'); await page.fill('#q', 'heterogenite cobalt'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .passage'); ok((await page.textContent('.msg.bot')).includes('Cours hydro'), 'Demander : cite le cours ajouté');
  await page.fill('#q', 'four a arc electrodes'); await page.press('#q', 'Enter');
  await page.waitForFunction(() => document.querySelectorAll('.msg.bot').length > 1 && document.querySelectorAll('.msg.bot')[1].querySelector('.passage'));
  ok((await page.locator('.msg.bot').last().textContent()).includes('page 1'), 'Demander : cite la page du PDF');

  // Assistant du site (fonction serveur simulée)
  await page.route('**/api/ask', async (route) => {
    const b = JSON.parse(route.request().postData());
    route.fulfill({ json: { text: `Réponse du site pour « ${b.question} » [1]. Extraits reçus : ${b.extracts.length}.` } });
  });
  await page.goto(base + '#/'); await page.goto(base + '#/ask'); await page.fill('#q', 'électrolyse du cuivre'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .cite'); ok((await page.textContent('.msg.bot')).includes('Réponse du site'), 'assistant du site : réponse sans clé');
  await page.unroute('**/api/ask');

  // Clé personnelle (Google simulé, aucun appel réel)
  await page.route('https://generativelanguage.googleapis.com/**', (route) => route.request().url().includes(':generateContent')
    ? route.fulfill({ json: { candidates: [{ content: { parts: [{ text: '**Idée clé** : la perlite apparaît à 727 °C [1].\n- ferrite\n- cémentite\nAs-tu compris ?' }] } }] } })
    : route.fulfill({ json: { models: [{ name: 'models/gemini-9-flash', supportedGenerationMethods: ['generateContent'] }] } }));
  await page.goto(base + '#/sources'); await page.fill('#key', 'test-key'); await page.click('#ksave');
  await page.waitForFunction(() => document.querySelector('#kmsg').textContent.includes('gemini-9-flash'));
  ok(true, 'clé personnelle : test et choix du modèle');
  await page.goto(base + '#/ask'); await page.fill('#q', 'perlite'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .cite'); ok((await page.textContent('.msg.bot')).includes('Idée clé'), 'clé personnelle : réponse avec citations');
  if (shots) await page.screenshot({ path: shots + '/6-demander.png' });

  // Sauvegarde : télécharger, tout effacer, restaurer
  await page.goto(base + '#/sources'); await page.waitForSelector('#bsave');
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#bsave')]);
  const bk = JSON.parse(await (await import('node:fs/promises')).readFile(await dl.path(), 'utf8'));
  ok(bk.app === 'forge' && bk.p.c.thermo && bk.sources.length >= 2 && !JSON.stringify(bk).includes('test-key'), 'sauvegarde : progression et notes, sans la clé Gemini');
  await page.evaluate(async () => { localStorage.removeItem('forge_p'); for (const s of await window.ForgeNotebook.Sources.all()) await window.ForgeNotebook.Sources.del(s.id); });
  await page.goto(base + '#/'); await page.goto(base + '#/sources'); await page.waitForSelector('#bfile');
  await page.setInputFiles('#bfile', { name: 'forge.json', mimeType: 'application/json', buffer: Buffer.from(JSON.stringify(bk)) });
  await page.waitForFunction(() => document.querySelectorAll('#list .src').length >= 2);
  ok(await page.evaluate(() => JSON.parse(localStorage.forge_p).c.thermo.step === 17), 'restauration : progression et notes retrouvées');
  await page.setInputFiles('#bfile', { name: 'x.json', mimeType: 'application/json', buffer: Buffer.from('{"a":1}') });
  await page.waitForTimeout(300);
  ok((await page.textContent('body')).includes('pas une sauvegarde Forge'), 'restauration : fichier étranger refusé');

  // Laboratoire : haut-fourneau
  await page.goto(base + '#/lab'); await page.waitForSelector('.lab-card');
  ok((await page.locator('a.lab-card').count()) === 1, 'labo : liste avec le haut-fourneau');
  await page.goto(base + '#/lab/haut-fourneau'); await page.waitForSelector('.lab3d canvas');
  ok(!(await page.isVisible('.nogl')), 'labo : la 3D s’affiche');
  await page.click('.zones button[data-z="cuve"]');
  ok((await page.textContent('.zone-info')).includes('Fe₃O₄ + CO'), 'labo : zone cuve et ses réactions');
  await page.click('#next'); ok((await page.textContent('#st-t')) === 'Soufflage' && (await page.textContent('.zone-info')).includes('Tuyères'), 'labo : étape suivante met la bonne zone en avant');
  await page.click('#cut'); ok((await page.getAttribute('#cut', 'aria-pressed')) === 'false', 'labo : vue en coupe désactivable');
  const b = await page.evaluate(() => window.__forgeLab.bilan(62, 380));
  ok(Math.abs(b.minerai - 1532) < 2 && Math.abs(b.gangue - 174) < 1 && Math.abs(b.laitier - 346) < 2 && Math.abs(b.oxygene - 406) < 1, 'labo : bilan matière (62 % Fe, 380 kg coke) = 1 532 kg minerai, 346 kg laitier');
  const lait = async () => page.evaluate(() => [...document.querySelectorAll('.bil div')].find((d) => d.textContent.includes('Laitier')).querySelector('dd').textContent);
  const l1 = await lait(); await page.fill('.fe', '66'); const l2 = await lait();
  ok(parseInt(l2.replace(/\D/g, '')) < parseInt(l1.replace(/\D/g, '')), 'labo : minerai plus riche → moins de laitier');
  // toucher le fourneau au centre sélectionne une zone
  await page.click('#reset'); await page.waitForTimeout(1000);
  const box = await page.locator('.lab3d canvas').boundingBox(); await page.mouse.click(box.x + box.width / 2, box.y + box.height * 0.45);
  ok((await page.locator('.zones button[aria-pressed="true"]').count()) === 1, 'labo : toucher le modèle choisit une zone');
  if (shots) { await page.locator('.lab3d').screenshot({ path: shots + '/8-labo.png' }); }
  await page.goto(base + '#/c/metgen'); ok(await page.isVisible('a.lab-card'), 'cours de métallurgie générale : lien vers le labo');

  // Cours complet (chimie physique) : texte long, formules, démonstrations, exercices corrigés
  await page.goto(base + '#/c/chimphys'); await page.waitForSelector('.cc-list');
  ok((await page.locator('.cc-list li').count()) === 8, 'cours complet : 8 chapitres listés');
  await page.click('.cc-list li:nth-child(3) a'); await page.waitForSelector('.cours .katex');
  ok((await page.textContent('.cours h1')).includes('Thermochimie'), 'cours complet : chapitre III ouvert');
  ok((await page.locator('.cours .katex').count()) > 40, 'cours complet : formules affichées par KaTeX');
  ok((await page.locator('.cours .katex-error').count()) === 0, 'cours complet : aucune formule en erreur');
  await page.click('.demo summary'); ok(await page.isVisible('.demo[open] ol li'), 'cours complet : une démonstration s’ouvre');
  const cex = page.locator('.cex').first(); let g3 = 0;
  while (await cex.locator('.step').count() && g3++ < 20) await cex.locator('.step').click();
  ok(await cex.locator('.answer').isVisible(), 'cours complet : un exercice se résout jusqu’à la réponse');
  const cq = page.locator('.cq').first(); await cq.locator('.choices button').first().click();
  ok(await cq.locator('.expl').isVisible(), 'cours complet : une question de vérification donne son explication');
  ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'cours complet : rien ne déborde sur téléphone');
  await page.click('#lu'); ok((await page.evaluate(() => JSON.parse(localStorage.forge_p).r.chimphys)).includes(2), 'cours complet : chapitre marqué comme lu');
  await page.click('.cnav a:last-child'); await page.waitForFunction(() => location.hash === '#/cours/chimphys/3');
  await page.waitForSelector('.cours h1'); ok((await page.textContent('.cours h1')).includes('Deuxième principe'), 'cours complet : chapitre suivant');
  if (shots) await page.screenshot({ path: shots + '/10-cours.png' });
  await page.goto(base + '#/ask?q=loi%20de%20Kirchhoff'); await page.waitForSelector('.passage');
  ok(await page.locator('.passage a[href^="#/cours/chimphys/"]').count() > 0, 'Demander : trouve un passage du cours complet');

  // Cours complet de thermodynamique appliquée : transformations, entropie, surfaces 3D
  await page.goto(base + '#/c/thermo'); await page.waitForSelector('.cc-list');
  ok((await page.locator('.cc-list li').count()) === 11, 'thermo complet : 11 chapitres listés');
  await page.goto(base + '#/cours/thermo/3'); await page.waitForSelector('.cviz .viz .tbil tr');
  ok((await page.textContent('.cours h1')).includes('transformations'), 'thermo complet : chapitre IV ouvert');
  ok((await page.locator('.ptype').count()) >= 3 && (await page.locator('.ptype dl.pt .r-piege').count()) >= 1, 'types de problèmes : fiches avec méthode et pièges');
  ok(await page.evaluate(() => document.querySelector('.ptypes').compareDocumentPosition(document.querySelector('.csec')) & 4), 'types de problèmes : avant la théorie');
  ok((await page.locator('.cours .katex-error').count()) === 0, 'thermo complet : aucune formule en erreur');
  const tz = page.locator('.cviz .viz').first();
  await tz.locator('.seg:not(.dir) button', { hasText: 'Isotherme' }).click(); await page.waitForTimeout(900);
  const tzr = await tz.locator('.readout').textContent(), tzb = await tz.locator('.tbil').textContent();
  ok(/W = .*Q = /.test(tzr) && tzb.includes('ΔS'), 'thermo complet : schéma des transformations avec W, Q et ΔS');
  await tz.locator('.seg:not(.dir) button', { hasText: 'Polytropique' }).click();
  ok(await tz.locator('.nn').isVisible(), 'thermo complet : l’exposant n apparaît en polytropique');
  ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'thermo complet : rien ne déborde sur téléphone');
  await page.goto(base + '#/cours/thermo/4'); await page.waitForSelector('.cviz .v3d');
  await page.waitForFunction(() => { const v = document.querySelector('.cviz .v3d'); return v.querySelector('canvas:not([hidden])') || !v.querySelector('.nogl').hidden; });
  ok(await page.getAttribute('.cviz .v3d .sf button[data-k="Tsp"]', 'aria-pressed') === 'true', 'thermo complet : la surface T-s-p s’ouvre au chapitre de l’entropie');
  if (shots) await page.locator('.cviz').first().screenshot({ path: shots + '/11-surface3d.png' });
  await page.goto(base + '#/ask?q=polytropique'); await page.waitForSelector('.passage');
  ok(await page.locator('.passage a[href^="#/cours/thermo/"]').count() > 0, 'Demander : trouve la polytropique dans le cours de thermodynamique');

  // Reconnaître le type : entraînement mélangé
  await page.goto(base + '#/reco/thermo'); await page.waitForSelector('.reco-q');
  ok((await page.locator('.reco-q').count()) >= 10, 'reconnaître le type : questions de tous les chapitres');
  await page.locator('.reco-q').first().locator('.choices button').first().click();
  ok(await page.locator('.reco-q').first().locator('.reco-link').isVisible(), 'reconnaître le type : lien vers le chapitre après la réponse');
  // Séance : formules dessinées dans une notion
  await page.goto(base + '#/c/fec'); await page.waitForSelector('dl.formulas .katex');
  ok((await page.locator('.katex-error').count()) === 0, 'cours court : formules sans erreur');
  // Modifier mes cours
  await page.goto(base + '#/choix'); await page.waitForSelector('#pick');
  for (const b of await page.locator('#pick input').all()) await b.uncheck();
  await page.check('#pick input[value="thermo"]'); await page.check('#pick input[value="metgen"]'); await page.click('#psave');
  await page.waitForFunction(() => document.querySelectorAll('.mine a').length === 2);
  ok(true, 'modifier mes cours : l’accueil ne montre que les 2 cours gardés');
  if (shots) await page.screenshot({ path: shots + '/1-accueil.png', fullPage: true });

  // Grand écran
  await page.setViewportSize({ width: 1440, height: 900 }); await page.goto(base); await page.waitForSelector('.mine a');
  ok(await page.isVisible('.nav .brand'), 'grand écran : navigation à gauche');
  await page.goto(base + '#/lab/haut-fourneau'); await page.waitForSelector('.lab3d canvas'); await page.waitForTimeout(500);
  if (shots) await page.screenshot({ path: shots + '/9-labo-bureau.png' });
  if (shots) await page.screenshot({ path: shots + '/7-bureau.png' });

  ok(errors.length === 0, 'aucune erreur JavaScript' + (errors.length ? ' : ' + errors.join(' | ') : ''));
} finally { await browser.close(); srv.kill(); }
process.exit(fails ? 1 : 0);
