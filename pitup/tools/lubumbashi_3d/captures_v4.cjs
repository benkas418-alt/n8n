const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true, locale: 'fr-FR',
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1' });
  const p = await c.newPage();
  // no prices in PitUp ads: hide any element whose own text holds an amount
  const hidePrices = () => {
    for (const el of document.querySelectorAll('body *')) {
      const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ');
      if (/\d[\d\s.,]*\s*(CDF|FC|\$|USD)|(CDF|FC|\$)\s*\d/.test(own)) el.style.visibility = 'hidden';
    }
  };
  for (const [n, u, k] of [['p_jacket','https://pi-tup.com/marketplace/product/83604e2e-b1ca-433c-a546-7c9491385668',3],['p_samba','https://pi-tup.com/marketplace/product/09e35915-b1c1-402a-b9d6-67e1c602531e'],['p_jordan','https://pi-tup.com/marketplace/product/8ca87d8f-2d46-4513-8c12-101fc06efe2f',1]]) {
    try {
      await p.goto(u, { waitUntil: 'networkidle', timeout: 60000 }); await p.waitForTimeout(3000);
      for (let i = 0; i < (k||0); i++) { await p.mouse.click(349, 303); await p.waitForTimeout(700); }
      await p.evaluate(hidePrices); await p.waitForTimeout(300);
      await p.screenshot({ path: `${n}.png` }); console.log('ok', n, await p.title());
    } catch (e) { console.log('fail', n, e.message.slice(0, 150)); }
  }
  await b.close();
})();
