/* StudyVault service worker: lets the installed app open offline.
   App files (page, scripts, styles, data) come from the network first so a new
   build shows up right away; the cached copy is used offline or when the
   network takes longer than a few seconds. Handout PDFs, the music and icons
   are served from cache once opened. Bump VERSION to drop old caches. */
var VERSION = 'sv-v13';
var NET_WAIT = 4000;
var SHELL = [
  './',
  'index.html',
  'styles.css',
  'app.css',
  'vault.css',
  'app.js',
  'data/data.js',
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
  var path = new URL(req.url).pathname;
  var appFile = req.mode === 'navigate' || /\.(html|js|mjs|css|webmanifest)$/.test(path) || /\/$/.test(path);
  var cached = caches.open(VERSION).then(function (cache) { return cache.match(key, { ignoreSearch: true }); });
  var net = fetch(req).then(function (res) {
    if (res.ok && res.status === 200) {
      var copy = res.clone();
      return caches.open(VERSION).then(function (cache) { return cache.put(key, copy); }).then(function () { return res; });
    }
    return res;
  });
  e.waitUntil(net.catch(function () {}));
  if (!appFile) {
    e.respondWith(cached.then(function (hit) { return hit || net; }));
    return;
  }
  // network first; fall back to the cache when offline or slow
  var slow = new Promise(function (resolve) { setTimeout(resolve, NET_WAIT); }).then(function () { return cached; });
  e.respondWith(Promise.race([net.catch(function () { return cached; }), slow]).then(function (res) {
    return res || net.catch(function () { return cached; }).then(function (r) { return r || Response.error(); });
  }));
});
