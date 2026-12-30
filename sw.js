/* Service worker for the installed app. Made by _tools/pwa.py from _tools/pwa_src/sw.js: don't edit /sw.js by hand.
   It only runs for people who installed the app or turned alerts on, never for ordinary readers.
   Pages: always the live page first. A saved copy shows only with no signal or a very slow one, and says when it was saved. */
var SHELL = 'nba-shell-b6bee464', PAGES = 'nba-pages-1', FILES = 'nba-files-1', PREFS = 'nba-prefs';
var SHELL_FILES = ["/app/offline/", "/assets/app/app.css?v=e168f168", "/assets/app/app.js?v=14064d76", "/assets/app/icon-192.png", "/assets/site.css?v=d1cd35df", "/assets/track.js?v=6219c2b0", "/assets/app/badge-96.png"];
var OFFLINE = '/app/offline/', API = "";
var SLOW_MS = 6000, MAX_PAGES = 60, MAX_FILES = 90, KEEP_DAYS = 14;

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(SHELL).then(function (c) {
    return c.addAll(SHELL_FILES.map(function (u) { return new Request(u, { cache: 'reload' }); }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('nba-shell-') === 0 && k !== SHELL; }).map(function (k) { return caches.delete(k); }));
  }).then(function () {
    return self.registration.navigationPreload ? self.registration.navigationPreload.enable() : null;
  }).then(function () { return self.clients.claim(); }));
});

function savedAt(r) { return r.headers.get('x-saved-at') || ''; }

function keepPage(path, res) {
  return res.text().then(function (t) {
    return caches.open(PAGES).then(function (c) {
      return c.put(path, new Response(t, { headers: { 'content-type': 'text/html; charset=utf-8', 'x-saved-at': new Date().toISOString() } }));
    });
  }).then(function () { return trimPages(); }).catch(function () {});
}

function trimPages() {
  return caches.open(PAGES).then(function (c) {
    return c.keys().then(function (ks) {
      return Promise.all(ks.map(function (k) { return c.match(k).then(function (r) { return { k: k, at: r ? savedAt(r) : '' }; }); }));
    }).then(function (all) {
      var old = new Date(Date.now() - KEEP_DAYS * 864e5).toISOString();
      all.sort(function (a, b) { return a.at < b.at ? 1 : -1; });
      return Promise.all(all.filter(function (x, i) { return i >= MAX_PAGES || x.at < old; }).map(function (x) { return c.delete(x.k); }));
    });
  });
}

function trimFiles() {
  return caches.open(FILES).then(function (c) {
    return c.keys().then(function (ks) { return Promise.all(ks.slice(0, Math.max(0, ks.length - MAX_FILES)).map(function (k) { return c.delete(k); })); });
  });
}

/* A saved page, marked so the page itself can say when it was saved. */
function savedPage(path, why) {
  return caches.open(PAGES).then(function (c) { return c.match(path); }).then(function (r) {
    if (!r) return null;
    return r.text().then(function (t) {
      return new Response(t.replace('<html ', '<html data-saved="' + savedAt(r) + '" data-why="' + why + '" '), { headers: { 'content-type': 'text/html; charset=utf-8' } });
    });
  });
}

function page(e, path) {
  var live = Promise.resolve(e.preloadResponse).then(function (r) { return r || fetch(e.request); });
  var kept = live.then(function (r) {
    if (r && r.status === 200 && !r.redirected && /text\/html/.test(r.headers.get('content-type') || '') && path.indexOf('/app/offline') !== 0) return keepPage(path, r.clone());
  }).catch(function () {});
  e.waitUntil(kept);
  if (API) e.waitUntil(stillHere());
  var slow = new Promise(function (ok) { setTimeout(function () { ok('slow'); }, SLOW_MS); });
  return Promise.race([live, slow]).then(function (r) {
    if (r === 'slow') return savedPage(path, 'slow').then(function (s) { return s || live; });
    if (r.status >= 500) return savedPage(path, 'down').then(function (s) { return s || r; });
    return r;
  }).catch(function () {
    return savedPage(path, 'offline').then(function (s) {
      return s || caches.match(OFFLINE).then(function (o) { return o || Response.error(); });
    });
  });
}

function fromCacheFirst(req) {
  return caches.match(req).then(function (hit) {
    return hit || fetch(req).then(function (r) {
      if (r.status === 200) { var k = r.clone(); caches.open(FILES).then(function (c) { return c.put(req, k); }).then(trimFiles).catch(function () {}); }
      return r;
    });
  });
}

function freshFirst(req) {
  return fetch(req).then(function (r) {
    if (r.status === 200) { var k = r.clone(); caches.open(FILES).then(function (c) { return c.put(req, k); }).then(trimFiles).catch(function () {}); }
    return r;
  }).catch(function () { return caches.match(req, { ignoreSearch: true }).then(function (h) { return h || Response.error(); }); });
}

self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET' || r.headers.has('range')) return;
  var u = new URL(r.url);
  if (u.origin !== self.location.origin) return;
  if (r.mode === 'navigate') {
    if (/\.[a-z0-9]{2,5}$/i.test(u.pathname)) return;           // a PDF or a feed, not a page
    e.respondWith(page(e, u.pathname));
  } else if (/^\/assets\/app\/app\.(js|css)$/.test(u.pathname)) {   // kept with this version, so the "saved copy" line never waits for a slow signal
    e.respondWith(caches.open(SHELL).then(function (c) { return c.match(u.pathname, { ignoreSearch: true }); }).then(function (h) { return h || fetch(r); }));
  } else if (u.search.indexOf('v=') > 0 || /^\/assets\/app\/.*\.png$/.test(u.pathname)) e.respondWith(fromCacheFirst(r));
  else if (/^\/(assets|images|data)\//.test(u.pathname) || /^\/[^/]+\.(png|ico)$/.test(u.pathname)) e.respondWith(freshFirst(r));
});

/* Saves the news page, key dates and the newest stories for reading with no signal. At most once every two hours. */
function saveForLater() {
  return caches.open(PREFS).then(function (p) {
    return p.match('/last-save').then(function (r) { return r ? r.text() : '0'; }).then(function (t) {
      if (Date.now() - Number(t) < 72e5) return;
      return fetch('/data/app.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (d) {
        var list = d.save.concat(d.stories.map(function (s) { return s.url; }).reverse());
        return list.reduce(function (prev, path) {
          return prev.then(function () {
            return fetch(path, { cache: 'no-cache' }).then(function (r) { if (r.status === 200) return keepPage(path, r); }).catch(function () {});
          });
        }, Promise.resolve()).then(function () { return p.put('/last-save', new Response(String(Date.now()))); });
      });
    });
  }).catch(function () {});
}

self.addEventListener('message', function (e) {
  if (e.data === 'save') e.waitUntil(saveForLater());
});

/* ---- Alerts. The message is in the standard "declarative web push" shape, so newer iPhones can show it without this code. ---- */
function safeUrl(u) {
  try { var x = new URL(u, self.location.origin); return x.origin === self.location.origin ? x.href : self.location.origin + '/'; } catch (e) { return self.location.origin + '/'; }
}
self.addEventListener('push', function (e) {
  var n = {};
  try { n = (e.data.json() || {}).notification || {}; } catch (x) {}
  // Always show something: iPhones stop alerts from a site that receives one and shows nothing.
  e.waitUntil(Promise.all([
    self.registration.showNotification(n.title || 'Nurtured by Aanchal', {
      body: n.body || 'There is something new for B.C. parents.', icon: '/assets/app/icon-192.png', badge: '/assets/app/badge-96.png',
      tag: n.tag || 'nba', lang: 'en-CA', data: { url: safeUrl(n.navigate || '/') }
    }),
    self.navigator.setAppBadge ? self.navigator.setAppBadge(1).catch(function () {}) : null
  ]));
});
self.addEventListener('notificationclick', function (e) {
  e.notification.close();
  var url = safeUrl((e.notification.data || {}).url || '/');
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(function (ws) {
    for (var i = 0; i < ws.length; i++) if (ws[i].navigate && ws[i].focus) {
      return ws[i].focus().then(function (w) { return w.navigate(url); }).catch(function () { return self.clients.openWindow(url); });
    }
    return self.clients.openWindow(url);
  }));
});
/* Once a week, tell our list this phone is still in use, so phones nobody uses can be deleted after a year. */
function stillHere() {
  return caches.open(PREFS).then(function (p) { return p.match('/alerts'); }).then(function (r) { return r ? r.json() : null; }).then(function (a) {
    if (!a || Date.now() - a.at < 6048e5) return;
    return self.registration.pushManager.getSubscription().then(function (s) {
      if (!s) return;
      return fetch(API + '/save', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ sub: s.toJSON(), topics: a.topics, old: a.endpoint }) }).then(function (r) {
        if (!r.ok) return;
        a.at = Date.now(); a.endpoint = s.endpoint;
        return caches.open(PREFS).then(function (p) { return p.put('/alerts', new Response(JSON.stringify(a))); });
      });
    });
  }).catch(function () {});
}
/* The phone's browser sometimes swaps its push address. Tell our list, or alerts would stop. */
self.addEventListener('pushsubscriptionchange', function (e) {
  if (!API) return;
  e.waitUntil(caches.open(PREFS).then(function (p) { return p.match('/alerts'); }).then(function (r) { return r ? r.json() : null; }).then(function (a) {
    if (!a) return;
    return Promise.resolve(e.newSubscription || self.registration.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: a.key })).then(function (s) {
      return fetch(API + '/save', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ sub: s.toJSON(), topics: a.topics, old: a.endpoint }) }).then(function () {
        a.endpoint = s.endpoint;
        return caches.open(PREFS).then(function (p) { return p.put('/alerts', new Response(JSON.stringify(a))); });
      });
    });
  }));
});
