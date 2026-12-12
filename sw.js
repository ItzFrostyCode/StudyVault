/* StudyVault service worker: lets the installed app open offline.
   App files are served from cache and refreshed in the background, so a new
   build shows up on the next launch. Handout PDFs and the music are cached
   the first time they are opened. Bump VERSION to drop old caches. */
var VERSION = 'sv-v5';
var SHELL = [
  './',
  'index.html',
  'styles.css',
  'app.css',
  'vault.css',
  'app.js',
  'data/data.js',
  'vendor/pdfjs/pdf.min.mjs',
  'vendor/pdfjs/pdf.worker.min.mjs',
  'manifest.webmanifest',
  'assets/logo.svg',
  'assets/icons/icon-192.png',
  'assets/icons/icon-512.png',
  'assets/icons/apple-touch-icon.png',
  'assets/icons/favicon-32.png'
];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(SHELL); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  if (req.headers.has('range')) return; // audio seeking: let the network handle partial requests
  var key = req.mode === 'navigate' ? 'index.html' : req;
  var cached = caches.open(VERSION).then(function (cache) { return cache.match(key, { ignoreSearch: true }); });
  var net = fetch(req).then(function (res) {
    if (res.ok && res.status === 200) {
      var copy = res.clone();
      return caches.open(VERSION).then(function (cache) { return cache.put(key, copy); }).then(function () { return res; });
    }
    return res;
  });
  e.waitUntil(net.catch(function () {}));
  e.respondWith(cached.then(function (hit) { return hit || net; }));
});
