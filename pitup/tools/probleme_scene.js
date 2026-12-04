// Timeline of build_probleme.py ("le problème d'abord", 4 Dec.). T (times) is set by the build script. One paused GSAP timeline.
const q = s => document.querySelector(s), qa = s => [...document.querySelectorAll(s)];
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), pr = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3);
const img = s => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = s; });

(async () => {
  await document.fonts.load('700 96px P'); await document.fonts.load('600 30px P'); await document.fonts.load('italic 96px S');
  const [MARKET, MEKOR, RDCAPP] = await Promise.all(['assets/app/market.jpg', 'assets/app/mekor.jpg', 'assets/app/rdc.jpg'].map(img));
  await Promise.all(qa('img').map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));

  // lines wider than the text column shrink to fit (the column is 904 px)
  for (const ln of qa('.cap .ln')) { const w = ln.scrollWidth; if (w > 904) ln.style.fontSize = (parseFloat(getComputedStyle(ln).fontSize) * 904 / w) + 'px'; }

  const tl = gsap.timeline({ paused: true });
  // ---- words rise out of their own mask when the voice says them; a blue box wipes in behind a key word
  for (const w of qa('.w')) {
    const at = +w.dataset.at - .06;
    tl.fromTo(w.querySelector('.i'), { yPercent: 140, y: 0 }, { yPercent: 0, y: 0, duration: .55, ease: 'power4.out' }, at);   // y:0 clears the CSS start offset
    const bx = w.querySelector('.bx'); if (bx) tl.fromTo(bx, { scaleX: 0 }, { scaleX: 1, duration: .45, ease: 'power3.out' }, at + .08);
  }
  // ---- the problem: each new line pushes the lines before it to grey
  for (const c of qa('.cap[data-grey]')) {
    const lns = [...c.querySelectorAll('.ln')];
    lns.forEach((ln, k) => { if (k < 2) return;   // "Tu fais un marché," stays one idea; greying starts with the first "puis un autre"
      const at = +ln.querySelector('.w').dataset.at - .06;
      tl.to(lns.slice(0, k).flatMap(l => [...l.querySelectorAll('.i')]), { color: '#c3c6cb', duration: .35, ease: 'power2.out' }, at); });
  }
  // ---- each caption leaves upward with a short blur when the next idea starts
  for (const c of qa('.cap')) tl.to(c, { y: -46, opacity: 0, filter: 'blur(8px)', duration: .32, ease: 'power2.in' }, +c.dataset.out);
  const out = (els, at) => tl.to(els, { y: -46, opacity: 0, filter: 'blur(8px)', duration: .32, ease: 'power2.in' }, at);

  // ---- the twist: the shirt was here all along; it comes in large on "là"
  tl.fromTo('#prod', { y: 90, opacity: 0, scale: .9 }, { y: 0, opacity: 1, scale: 1, duration: .6, ease: 'power3.out' }, T.la - .1);
  tl.to('#prod', { y: 260, scale: .3, opacity: 0, duration: .5, ease: 'power2.in' }, T.d - .42);   // pulled into the phone that rises
  // ---- the phone (phone3d.py), slightly turned; it settles slowly while it is on screen
  tl.fromTo('#ph', { y: 1250, rotationY: -34, rotationX: 14, rotationZ: -4 }, { y: 0, scale: 1.1, rotationY: -16, rotationX: 6, rotationZ: -2, duration: .9, ease: 'power3.out' }, T.d - .3);
  tl.to('#ph', { rotationY: -7, rotationX: 3, rotationZ: 0, duration: T.f - T.d - .8, ease: 'sine.inOut' }, T.d + .6);
  tl.to('#ph', { y: 1300, rotationX: -10, duration: .5, ease: 'power2.in' }, T.f - .5);
  // ---- the ending of v7: logo, signature, stores
  out(['#hd', '#hd2'], T.pit - .45);
  tl.fromTo('#lockup', { opacity: 0 }, { opacity: 1, duration: .2 }, T.pit - .12);
  tl.fromTo('#lockup .ic', { scale: .6, rotation: -8 }, { scale: 1, rotation: 0, duration: .6, ease: 'back.out(1.6)' }, T.pit - .12);
  tl.fromTo('#lockup .wm img', { xPercent: -105 }, { xPercent: 0, duration: .6, ease: 'power4.out' }, T.pit + .12);
  tl.fromTo('#bdg', { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: 'power3.out' }, T.fend + .15);

  // ---- the phone screen: the Marché, then the MekorStore page on "Tu trouves", the shirt on "maillot", the tap, "Commande envoyée"
  const pc = q('#pscr'), pg = pc.getContext('2d'), GLASS = q('#glass3d'), PCH = pc.height;
  const rr = (x, y, w, h, r) => { pg.beginPath(); pg.roundRect(x, y, w, h, r); };
  const shot = (im, a, dy) => { if (a <= 0) return; pg.save(); pg.globalAlpha = a; pg.drawImage(im, 0, dy, 620, 620 * im.height / im.width); pg.restore(); };
  const T1 = +q('#capF .w').dataset.at;   // "Tu trouves"
  function drawPhone(t) {
    pg.fillStyle = '#fff'; pg.fillRect(0, 0, 620, PCH);
    const k1 = eo(pr(t, T1 - .2, .4)), k2 = eo(pr(t, T.maillot - .2, .4));
    shot(MARKET, 1 - k1, -120 * k1);
    shot(MEKOR, k1 * (1 - k2), 60 * (1 - k1) - 120 * k2);
    shot(RDCAPP, k2, 60 * (1 - k2));
    if (t >= T.maillot) {   // "Acheter maintenant" button centre 954,2443 in the 1290-wide capture (measured 4 Dec.)
      const s = 620 / 1290, bx = 954 * s, by = 2443 * s, p2 = pr(t, T.tap, .12) * (1 - pr(t, T.tap + .15, .2));
      if (p2 > 0) { pg.fillStyle = `rgba(0,0,0,${.18 * p2})`; rr(666 * s, 2380 * s, 576 * s, 126 * s, 30 * s); pg.fill(); }
      if (t > T.tap - .25 && t < T.tap + .6) {
        pg.strokeStyle = `rgba(31,136,201,${.9 * (1 - pr(t, T.tap + .1, .5))})`; pg.lineWidth = 6; pg.beginPath(); pg.arc(bx, by, 26 + 40 * pr(t, T.tap, .5), 0, 7); pg.stroke();
        pg.fillStyle = 'rgba(13,27,42,.35)'; pg.beginPath(); pg.arc(bx, by, 26 * (1 - .2 * p2), 0, 7); pg.fill();
      }
      const sh = eo(pr(t, T.sheet, .3));
      if (sh > 0) {   // the button turns into "Commande envoyée"
        pg.save(); pg.globalAlpha = sh; pg.fillStyle = '#1f88c9'; rr(666 * s, 2380 * s, 576 * s, 126 * s, 30 * s); pg.fill();
        pg.fillStyle = '#fff'; pg.font = '700 21px P'; pg.textAlign = 'center'; pg.textBaseline = 'middle'; pg.fillText('Commande envoyée', bx, by); pg.restore();
      }
    }
    GLASS.style.backgroundPosition = `${100 - 100 * pr(t, T.d, 1.6)}% 0`;   // one light pass on the glass
  }
  tl.to({}, { duration: T.D, onUpdate() { drawPhone(tl.time()); } }, 0);
  drawPhone(0);
  window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
})();
