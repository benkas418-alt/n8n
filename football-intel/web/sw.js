/* D127: offline copy of the private site. Online, every request goes to the network first and
   the answer is stored; offline, or when the network is too slow, the last stored copy answers.
   Sign-in calls (/auth/v1/) are never stored. Signing out deletes the stored data. */
const SHELL = "fi-shell-v11";
const DATA = "fi-data-v2";
const SUPABASE = "https://mnwyipiakbleihdfpegg.supabase.co";
const SHELL_FILES = ["./", "index.html", "value.html", "app.js", "names.js", "nav.js", "style.css", "value.css",
  "value.js", "anime.min.js", "site.js", "site.css", "config.js", "betpawa-paste.js", "manifest.webmanifest", "icons/icon-192.png"];
// Versioned CDN files never change: cache first.
const CDN = ["https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js",
  "https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"];
// On a slow network, show the stored copy after this delay; the network answer still updates it.
const SLOW_MS = 5000;

self.addEventListener("install", (event) => {
  event.waitUntil((async () => {
    const shell = await caches.open(SHELL);
    await shell.addAll(SHELL_FILES.map((f) => new Request(f, { cache: "reload" })));
    // A CDN failure must not block the install: the files are stored on first use anyway.
    await Promise.all(CDN.map((u) => shell.add(new Request(u, { mode: "cors" })).catch(() => {})));
    await self.skipWaiting();
  })());
});

self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    const keep = new Set([SHELL, DATA]);
    for (const name of await caches.keys()) if (!keep.has(name)) await caches.delete(name);
    await self.clients.claim();
  })());
});

// Tell the page whether its data is fresh, or a stored copy ("offline" or "slow").
function notify(event, state) {
  if (!event.clientId) return;
  event.waitUntil(self.clients.get(event.clientId).then((c) => c && c.postMessage({ fi: state })));
}

// Supabase answers made without a signed-in user (the token is then the public key) are not kept.
const signedIn = (req) => {
  const auth = req.headers.get("authorization");
  return !!auth && auth !== `Bearer ${req.headers.get("apikey")}`;
};

async function networkFirst(event, cacheName, matchOptions, report = false) {
  const req = event.request;
  const cache = await caches.open(cacheName);
  const keep = cacheName !== DATA || signedIn(req);
  const network = fetch(req).then((res) => {
    // Google Fonts CSS comes back opaque (no CORS): store it too.
    if (keep && (res.ok || res.type === "opaque")) event.waitUntil(cache.put(req, res.clone()));
    return res;
  });
  network.catch(() => {}); // when the stored copy already answered
  const stored = await cache.match(req, matchOptions);
  if (!stored) {
    return network.catch((e) => { if (report) notify(event, "offline"); throw e; });
  }
  const slow = new Promise((resolve) => setTimeout(() => resolve(null), SLOW_MS));
  let res = null;
  let why = "slow";
  try { res = await Promise.race([network, slow]); } catch { why = "offline"; }
  if (report) notify(event, res ? "fresh" : why);
  return res || stored;
}

async function cacheFirst(event) {
  const cached = await caches.match(event.request);
  if (cached) return cached;
  const res = await fetch(event.request);
  if (res.ok || res.type === "opaque") {
    const copy = res.clone();
    event.waitUntil(caches.open(SHELL).then((c) => c.put(event.request, copy)));
  }
  return res;
}

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin === self.location.origin) {
    // Pages: one stored copy per page, whatever the query string (?invite=...).
    const opts = req.mode === "navigate" ? { ignoreSearch: true } : undefined;
    event.respondWith(networkFirst(event, SHELL, opts));
  } else if (url.origin === SUPABASE && url.pathname.startsWith("/rest/v1/")) {
    // The stored answer was made with another token: ignore Vary on the headers.
    event.respondWith(networkFirst(event, DATA, { ignoreVary: true }, true));
  } else if (url.origin === "https://cdn.jsdelivr.net" || url.origin === "https://fonts.gstatic.com") {
    event.respondWith(cacheFirst(event));
  } else if (url.origin === "https://fonts.googleapis.com") {
    event.respondWith(networkFirst(event, SHELL));
  }
  // Everything else (sign-in, realtime) goes to the network untouched.
});
