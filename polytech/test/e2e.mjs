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
  const errors = []; page.on('pageerror', (e) => errors.push(e.message)); page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));
  await page.goto(base); await page.waitForSelector('.course');
  ok((await page.locator('.course').count()) === 5, 'accueil : 5 cours');
  if (shots) await page.screenshot({ path: shots + '/1-accueil.png', fullPage: true });

  for (const id of ['cristallo', 'fec', 'traction', 'thermo', 'electro']) {
    await page.goto(base + '#/c/' + id); await page.waitForSelector('.viz canvas');
    ok((await page.locator('.viz canvas').count()) === 1, `leçon ${id} : animation affichée`);
  }
  // Diagramme Fe-C : valeurs de manuel
  const r = await page.evaluate(() => { const F = window.ForgeViz.FeC; return [F.region(0.77, 700).d, F.region(0.4, 700).d, F.region(0.4, 900).n, F.region(1.2, 800).n, F.region(3, 1200).n, F.region(1, 1600).n]; });
  ok(r[0].includes('100 % perlite'), 'Fe-C : 0,77 % C sous 727 °C = perlite');
  ok(r[1].includes('≈ 51 % perlite'), 'Fe-C : 0,4 % C = 51 % perlite (règle des leviers)');
  ok(r[2] === 'Austénite γ', 'Fe-C : 0,4 % C à 900 °C = austénite');
  ok(r[3] === 'Austénite + cémentite', 'Fe-C : 1,2 % C à 800 °C = austénite + cémentite');
  ok(r[4] === 'Liquide + austénite', 'Fe-C : 3 % C à 1200 °C = liquide + austénite');
  ok(r[5] === 'Liquide', 'Fe-C : 1600 °C = liquide');

  // Leçon + quiz
  await page.goto(base + '#/c/fec'); await page.waitForSelector('#step');
  if (shots) { await page.waitForTimeout(400); await page.screenshot({ path: shots + '/2-lecon-fec.png' }); }
  await page.click('#next'); ok((await page.textContent('#step')).includes('Étape 2'), 'étapes : bouton Suivant');
  const qs = page.locator('#quiz .q');
  for (let k = 0; k < await qs.count(); k++) await qs.nth(k).locator('.choices button').first().click();
  ok(await page.isVisible('#score'), 'quiz : score affiché à la fin');
  ok(await page.evaluate(() => JSON.parse(localStorage.forge_p).c.fec.best >= 0), 'quiz : progression enregistrée');

  // Réviser
  await page.goto(base + '#/review'); await page.waitForSelector('.flash');
  await page.click('.flash'); await page.click('#grade .btn');
  ok((await page.textContent('#deck')).includes('2 /'), 'cartes : passage à la carte suivante');

  // Demander sans clé : passages
  await page.goto(base + '#/ask'); await page.fill('#q', 'Pourquoi la perlite se forme à 727 °C ?'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .passage');
  ok((await page.textContent('.msg.bot')).includes('Diagramme Fer-Carbone'), 'Demander : passage de la bonne leçon');
  if (shots) await page.screenshot({ path: shots + '/3-demander.png' });

  // Mes cours : texte collé + PDF
  await page.goto(base + '#/sources'); await page.click('summary');
  await page.fill('#pname', 'Cours hydro'); await page.fill('#ptext', 'La lixiviation en tas du minerai oxyde de cobalt utilise du dioxyde de soufre comme reducteur pour dissoudre l heterogenite.');
  await page.click('#padd'); await page.waitForSelector('.src');
  const f = path.join(root, 'test', '_t.pdf'); writeFileSync(f, pdf('Le four a arc electrique fond la ferraille avec des electrodes en graphite.'));
  await page.setInputFiles('#file', f); await page.waitForFunction(() => document.querySelectorAll('.src').length === 2, null, { timeout: 15000 });
  ok(true, 'Mes cours : texte collé et PDF importés');
  await page.goto(base + '#/ask'); await page.fill('#q', 'heterogenite cobalt'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .passage'); ok((await page.textContent('.msg.bot')).includes('Cours hydro'), 'Demander : cite le cours ajouté');
  await page.fill('#q', 'four a arc electrodes'); await page.press('#q', 'Enter');
  await page.waitForFunction(() => document.querySelectorAll('.msg.bot .passage').length > 1);
  ok((await page.locator('.msg.bot').last().textContent()).includes('page 1'), 'Demander : cite la page du PDF');

  // IA simulée (aucun appel réel à Google pendant le test)
  await page.route('https://generativelanguage.googleapis.com/**', (route) => route.request().url().includes(':generateContent')
    ? route.fulfill({ json: { candidates: [{ content: { parts: [{ text: '**Idée clé** : la perlite apparaît à 727 °C [1].\n- ferrite\n- cémentite\nAs-tu compris ?' }] } }] } })
    : route.fulfill({ json: { models: [{ name: 'models/gemini-9-flash', supportedGenerationMethods: ['generateContent'] }] } }));
  await page.goto(base + '#/sources'); await page.fill('#key', 'test-key'); await page.click('#ksave');
  await page.waitForFunction(() => document.querySelector('#kmsg').textContent.includes('gemini-9-flash'));
  ok(true, 'Clé IA : test et choix du modèle');
  await page.goto(base + '#/ask'); await page.fill('#q', 'perlite'); await page.press('#q', 'Enter');
  await page.waitForSelector('.msg.bot .cite'); ok((await page.textContent('.msg.bot')).includes('Idée clé'), 'IA : réponse affichée avec citations');
  if (shots) await page.screenshot({ path: shots + '/4-ia.png' });

  ok(errors.length === 0, 'aucune erreur JavaScript' + (errors.length ? ' : ' + errors.join(' | ') : ''));
} finally { await browser.close(); srv.kill(); }
process.exit(fails ? 1 : 0);
