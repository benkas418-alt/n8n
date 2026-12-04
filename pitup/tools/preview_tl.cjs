// Stills of any HyperFrames project at given times (seeks window.__timelines.main): node preview_tl.cjs <dir> <out_prefix> t1 t2 ...
// Never return the timeline from page.evaluate / waitForFunction: Playwright tries to copy the whole GSAP object and hangs.
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const [dir, out, ...ts] = process.argv.slice(2);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.woff2': 'font/woff2', '.wav': 'audio/wav', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg' };
const srv = http.createServer((q, r) => {
  const f = path.join(dir, decodeURIComponent(q.url.split('?')[0]));
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
}).listen(8771, async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto('http://127.0.0.1:8771/index.html');
  await p.waitForFunction(() => !!(window.__timelines && window.__timelines.main), null, { timeout: 120000, polling: 500 });
  for (const t of ts) {
    await p.evaluate(t => { window.__timelines.main.seek(+t, false); }, t);   // false: run onUpdate callbacks, as the renderer does
    await p.waitForTimeout(60);
    await p.screenshot({ path: `${out}_${t}.png` });
  }
  await b.close(); srv.close();
});
