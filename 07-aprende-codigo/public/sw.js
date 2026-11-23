/* Service worker de Aprende código (Bilsop). Sube VERSION para renovar la caché de la app. */
const VERSION = "v7";
const BUILD = "sw-3d588c";
const APP = "app-" + VERSION, COURSES = "cursos-" + VERSION, RUNTIMES = "runtimes-" + VERSION;
const SHELL = ["/", "/index.html", "/app.js", "/app.css", "/cloud.js", "/fonts.css", "/manifest.webmanifest",
  "/img/bilsop-mark.png", "/img/bilsop-logo.png", "/img/icon-192.png", "/img/icon-512.png",
  "/fonts/Inter-400.ttf", "/fonts/Inter-500.ttf", "/fonts/Inter-600.ttf", "/fonts/Inter-700.ttf",
  "/fonts/JetBrainsMono-Regular.ttf", "/fonts/JetBrainsMono-Medium.ttf"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(APP).then(c => Promise.all(SHELL.map(u => c.add(u).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => ![APP, COURSES, RUNTIMES].includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

async function swr(cacheName, req) {
  const cache = await caches.open(cacheName), hit = await cache.match(req);
  const net = fetch(req).then(r => { if (r && r.ok) cache.put(req, r.clone()); return r; }).catch(() => null);
  return hit || (await net) || new Response("", { status: 504 });
}
async function cacheFirst(cacheName, req) {
  const cache = await caches.open(cacheName), hit = await cache.match(req);
  if (hit) return hit;
  const r = await fetch(req); if (r && r.ok) cache.put(req, r.clone()); return r;
}
async function networkFirst(cacheName, req, fallbackKey) {
  const cache = await caches.open(cacheName);
  try { const r = await fetch(req); if (r && r.ok) cache.put(fallbackKey || req, r.clone()); return r; }
  catch (e) { return (await cache.match(fallbackKey || req)) || new Response("", { status: 504 }); }
}

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const u = new URL(req.url), p = u.pathname;
  if (p.startsWith("/api/course")) return e.respondWith(swr(COURSES, req));          // cursos: stale-while-revalidate
  if (p.startsWith("/api/")) return;                                                   // el resto de la API siempre a la red
  if (u.origin !== location.origin) return;
  if (p.startsWith("/runners/") || p.startsWith("/vendor/")) return e.respondWith(cacheFirst(RUNTIMES, req));   // runtimes WASM
  if (req.mode === "navigate") return e.respondWith(networkFirst(APP, req, "/index.html"));
  e.respondWith(swr(APP, req));                                                        // app: sirve de caché y se renueva
});
