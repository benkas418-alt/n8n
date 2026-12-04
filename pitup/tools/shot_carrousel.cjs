// One image per <section class="s"> of a carousel page (viewport W x H, 1080 x 1440 by default). JPEG quality 92 (the founder downloads them one by one on his phone).
// usage: DSF=3 node shot_carrousel.cjs <page.html> <out dir> [name prefix]
const { chromium } = require('playwright'); const fs = require('fs');
(async () => {
  const [page, out, pre = 'PitUp-carrousel'] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: Number(process.env.W || 1080), height: Number(process.env.H || 1440) }, deviceScaleFactor: Number(process.env.DSF || 1) });
  await p.goto('file://' + page); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
  const n = await p.$$eval('section.s', e => e.length);
  for (let i = 0; i < n; i++) {
    const el = await p.$('#s' + i);
    await el.screenshot({ path: `${out}/${pre}-${String(i + 1).padStart(2, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  await b.close(); console.log(n, 'images in', out);
})();
