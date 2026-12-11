// Service worker : l'application entière reste sur l'appareil. Changer VERSION à chaque mise à jour des fichiers.
const VERSION = 'forge-v9';
const KATEX_FONTS = ['KaTeX_AMS-Regular.woff2','KaTeX_Caligraphic-Bold.woff2','KaTeX_Caligraphic-Regular.woff2','KaTeX_Fraktur-Bold.woff2','KaTeX_Fraktur-Regular.woff2','KaTeX_Main-Bold.woff2','KaTeX_Main-BoldItalic.woff2','KaTeX_Main-Italic.woff2','KaTeX_Main-Regular.woff2','KaTeX_Math-BoldItalic.woff2','KaTeX_Math-Italic.woff2','KaTeX_SansSerif-Bold.woff2','KaTeX_SansSerif-Italic.woff2','KaTeX_SansSerif-Regular.woff2','KaTeX_Script-Regular.woff2','KaTeX_Size1-Regular.woff2','KaTeX_Size2-Regular.woff2','KaTeX_Size3-Regular.woff2','KaTeX_Size4-Regular.woff2','KaTeX_Typewriter-Regular.woff2'];
const FILES = ['./', 'index.html', 'css/app.css', 'js/content.js', 'js/viz.js', 'js/notebook.js', 'js/app.js', 'js/math.js', 'js/lab.js', 'js/cours.js', 'js/cours/chimphys.js', 'js/cours/thermo.js', 'js/thermo3d.js', 'vendor/katex/katex.min.js', 'vendor/katex/katex.min.css', 'vendor/three/three.module.min.js', 'vendor/three/OrbitControls.js',
  'manifest.webmanifest', 'img/icon-192.png', 'img/icon-512.png', 'fonts/instrument-sans-latin-400-normal.woff2', 'fonts/instrument-sans-latin-500-normal.woff2', 'fonts/instrument-sans-latin-600-normal.woff2', 'fonts/instrument-serif-latin-400-normal.woff2', 'vendor/pdfjs/pdf.min.mjs', 'vendor/pdfjs/pdf.worker.min.mjs'];
self.addEventListener('install', (e) => e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FILES)).then(() => caches.open(VERSION)).then((c) => Promise.all(KATEX_FONTS.map((f) => c.add('vendor/katex/fonts/' + f).catch(() => {})))).then(() => self.skipWaiting())));
self.addEventListener('activate', (e) => e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', (e) => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin || u.pathname.includes('/api/')) return; // l'IA (Google) n'est jamais mise en cache
  if (e.request.mode === 'navigate') {
    e.respondWith(fetch(e.request).then((r) => { caches.open(VERSION).then((c) => c.put('index.html', r.clone())); return r; }).catch(() => caches.match('index.html')));
    return;
  }
  e.respondWith(caches.match(e.request).then((hit) => hit || fetch(e.request)));
});
