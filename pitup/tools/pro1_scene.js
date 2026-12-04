// Timeline of build_pro1.py ("motion pro"). T (times) is set by the build script. Everything is driven by one paused GSAP timeline.
const q = s => document.querySelector(s), qa = s => [...document.querySelectorAll(s)];
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), pr = (t, a, d) => cl((t - a) / d);
const eo = x => 1 - Math.pow(1 - x, 3);
const img = s => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = s; });

(async () => {
  await document.fonts.load('700 96px P'); await document.fonts.load('600 30px P'); await document.fonts.load('italic 96px S');
  const [MARKET, RDCAPP] = await Promise.all(['assets/app/market.jpg', 'assets/app/rdc.jpg'].map(img));
  await Promise.all(qa('img').map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; })));

  // lines wider than the text column shrink to fit (the column is 904 px)
  for (const ln of qa('.cap .ln')) { const w = ln.scrollWidth; if (w > 904) ln.style.fontSize = (parseFloat(getComputedStyle(ln).fontSize) * 904 / w) + 'px'; }

  const tl = gsap.timeline({ paused: true });
  // ---- words: each one rises out of its own mask when the voice says it; a blue box wipes in behind a key word
  for (const w of qa('.w')) {
    const at = +w.dataset.at - .06;
    tl.fromTo(w.querySelector('.i'), { yPercent: 115, y: 0 }, { yPercent: 0, y: 0, duration: .55, ease: 'power4.out' }, at);   // y:0 clears the CSS start offset GSAP reads as px
    const bx = w.querySelector('.bx'); if (bx) tl.fromTo(bx, { scaleX: 0 }, { scaleX: 1, duration: .45, ease: 'power3.out' }, at + .08);
  }
  // ---- each caption leaves upward with a short blur when the next idea starts
  for (const c of qa('.cap')) tl.to(c, { y: -46, opacity: 0, filter: 'blur(8px)', duration: .32, ease: 'power2.in' }, +c.dataset.out);
  const out = (els, at) => tl.to(els, { y: -46, opacity: 0, filter: 'blur(8px)', duration: .32, ease: 'power2.in' }, at);

  // ---- A: the shops of Lubumbashi
  tl.fromTo('.lg', { y: 60, opacity: 0, scale: .92 }, { y: 0, opacity: 1, scale: 1, duration: .6, ease: 'power3.out', stagger: .07 }, T.ici - .5);
  tl.fromTo('#pill', { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: 'power3.out' }, T.ici);
  out(['#row', '#pill'], T.b - .3);
  // ---- B: one real product per category she names, with its shop
  T.cat.forEach((t, i) => tl.fromTo('#pc' + i, { y: 70, opacity: 0, scale: .94 }, { y: 0, opacity: 1, scale: 1, duration: .6, ease: 'power3.out' }, t - .1));
  // the cards are pulled into the phone that rises
  qa('.pc').forEach((c, i) => {
    const r = c.getBoundingClientRect(), dx = 540 - (r.left + r.width / 2), dy = 1180 - (r.top + r.height / 2);
    tl.to(c, { x: dx, y: dy, scale: .25, opacity: 0, duration: .5, ease: 'power2.in' }, T.c - .42 + i * .04);
  });
  // ---- C, D: the phone of build_launch3.py, slightly turned; it settles slowly while it is on screen
  tl.fromTo('#ph', { y: 1250, rotationY: -34, rotationX: 14, rotationZ: -4 }, { y: 0, scale: 1.12, rotationY: -16, rotationX: 6, rotationZ: -2, duration: .9, ease: 'power3.out' }, T.c - .3);
  tl.to('#ph', { rotationY: -7, rotationX: 3, rotationZ: 0, duration: T.nous - T.c - .8, ease: 'sine.inOut' }, T.c + .6);
  tl.to('#ph', { x: -150, rotationY: -12, duration: .6, ease: 'power3.inOut' }, T.nous - .2);
  tl.fromTo('#dl', { x: 140, opacity: 0 }, { x: 0, opacity: 1, duration: .55, ease: 'power3.out' }, T.nous);
  const rt = q('#rt'), rl = rt.getTotalLength(); rt.style.strokeDasharray = rl; rt.style.strokeDashoffset = rl;
  tl.to(rt, { strokeDashoffset: 0, duration: .8, ease: 'power2.inOut' }, T.nous + .25);
  tl.to('#ph', { y: 1300, rotationX: -10, duration: .5, ease: 'power2.in' }, T.e - .5);
  tl.to('#dl', { y: 500, opacity: 0, duration: .45, ease: 'power2.in' }, T.e - .5);
  // ---- E: one shop gets its orders; the growth line draws itself (no figures)
  tl.fromTo('#shop', { y: 80, opacity: 0 }, { y: 0, opacity: 1, duration: .6, ease: 'power3.out' }, T.e - .05);
  const gr = q('#gr'), gl = gr.getTotalLength(); gr.style.strokeDasharray = gl; gr.style.strokeDashoffset = gl;
  tl.to(gr, { strokeDashoffset: 0, duration: .9, ease: 'power2.inOut' }, T.gran - .05);
  tl.fromTo('#n1', { y: 40, scale: .92, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: .5, ease: 'back.out(1.6)' }, T.ecmd + .05);
  tl.fromTo('#n2', { y: 40, scale: .92, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: .5, ease: 'back.out(1.6)' }, T.gran + .05);
  out(['#shop', '#n1', '#n2'], T.f - .35);
  // ---- F: the logo, the signature, the stores
  out(['#hd', '#hd2'], T.pit - .45);
  tl.fromTo('#lockup', { opacity: 0 }, { opacity: 1, duration: .2 }, T.pit - .12);
  tl.fromTo('#lockup .ic', { scale: .6, rotation: -8 }, { scale: 1, rotation: 0, duration: .6, ease: 'back.out(1.6)' }, T.pit - .12);
  tl.fromTo('#lockup .wm img', { xPercent: -105 }, { xPercent: 0, duration: .6, ease: 'power4.out' }, T.pit + .12);
  tl.fromTo('#bdg', { y: 40, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: 'power3.out' }, T.fend + .15);

  // ---- the phone screen: the Marché, then the Congo shirt page, the tap on "Acheter maintenant" and "Commande envoyée"
  const pc = q('#pscr'), pg = pc.getContext('2d'), GLASS = q('#glass3d'), PCH = pc.height;
  const rr = (x, y, w, h, r) => { pg.beginPath(); pg.roundRect(x, y, w, h, r); };
  function drawPhone(t) {
    pg.fillStyle = '#fff'; pg.fillRect(0, 0, 620, PCH);
    const k = eo(pr(t, T.d - .2, .4));
    if (k < 1) pg.drawImage(MARKET, 0, -120 * k, 620, 620 * MARKET.height / MARKET.width);
    if (k > 0) { pg.save(); pg.globalAlpha = k; pg.drawImage(RDCAPP, 0, 60 * (1 - k), 620, 620 * RDCAPP.height / RDCAPP.width); pg.restore(); }
    if (t >= T.d) {   // button centre 954,2443 in the 1290-wide capture (measured 4 Dec.)
      const s = 620 / 1290, bx = 954 * s, by = 2443 * s, p2 = pr(t, T.tap, .12) * (1 - pr(t, T.tap + .15, .2));
      if (p2 > 0) { pg.fillStyle = `rgba(0,0,0,${.18 * p2})`; rr(666 * s, 2380 * s, 576 * s, 126 * s, 30 * s); pg.fill(); }
      if (t > T.tap - .25 && t < T.tap + .6) {
        pg.strokeStyle = `rgba(31,136,201,${.9 * (1 - pr(t, T.tap + .1, .5))})`; pg.lineWidth = 6; pg.beginPath(); pg.arc(bx, by, 26 + 40 * pr(t, T.tap, .5), 0, 7); pg.stroke();
        pg.fillStyle = 'rgba(13,27,42,.35)'; pg.beginPath(); pg.arc(bx, by, 26 * (1 - .2 * p2), 0, 7); pg.fill();
      }
      const sh = eo(pr(t, T.sheet, .35));
      if (sh > 0) {
        const y = PCH - 300 * sh; pg.fillStyle = '#fff'; pg.shadowColor = 'rgba(0,0,0,.25)'; pg.shadowBlur = 30; rr(20, y, 580, 260, 34); pg.fill(); pg.shadowColor = 'transparent';
        pg.fillStyle = '#1f88c9'; pg.beginPath(); pg.arc(80, y + 90, 30, 0, 7); pg.fill();
        pg.strokeStyle = '#fff'; pg.lineWidth = 7; pg.beginPath(); pg.moveTo(66, y + 90); pg.lineTo(77, y + 101); pg.lineTo(96, y + 79); pg.stroke();
        pg.font = '700 34px P'; pg.fillStyle = '#0d1b2a'; pg.textAlign = 'left'; pg.fillText('Commande envoyée', 130, y + 80);
        pg.font = '600 34px P'; pg.fillStyle = '#8a8f96'; pg.fillText('à MekorStore', 130, y + 125);
      }
    }
    GLASS.style.backgroundPosition = `${100 - 100 * pr(t, T.c, 1.6)}% 0`;   // one light pass on the glass
  }
  tl.to({}, { duration: T.D, onUpdate() { drawPhone(tl.time()); } }, 0);
  drawPhone(0);
  window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl; tl.seek(0);
})();
