// Service worker : l'application entière reste sur l'appareil. Changer VERSION à chaque mise à jour des fichiers.
const VERSION = 'forge-v6';
const FILES = ['./', 'index.html', 'css/app.css', 'js/content.js', 'js/viz.js', 'js/notebook.js', 'js/app.js', 'js/lab.js', 'vendor/three/three.module.min.js', 'vendor/three/OrbitControls.js',
  'manifest.webmanifest', 'img/icon-192.png', 'img/icon-512.png', 'fonts/instrument-sans-latin-400-normal.woff2', 'fonts/instrument-sans-latin-500-normal.woff2', 'fonts/instrument-sans-latin-600-normal.woff2', 'fonts/instrument-serif-latin-400-normal.woff2', 'vendor/pdfjs/pdf.min.mjs', 'vendor/pdfjs/pdf.worker.min.mjs'];
self.addEventListener('install', (e) => e.waitUntil(caches.open(VERSION).then((c) => c.addAll(FILES)).then(() => self.skipWaiting())));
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
