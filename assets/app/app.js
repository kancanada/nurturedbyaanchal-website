/* The installed app: bottom bar, saved pages, "new stories" refresh, install steps and alerts.
   Made by _tools/pwa.py from _tools/pwa_src/app.js: don't edit /assets/app/app.js by hand.
   Loads only inside the installed app and on /app/. Ordinary readers never get it. */
(function () {
  var TABS = [{"name": "News", "url": "/news/", "icon": "<path d=\"M4 5h13v14H6a2 2 0 01-2-2z\"/><path d=\"M17 9h3v8a2 2 0 01-2 2M7.5 9h6M7.5 12.5h6M7.5 16h4\"/>"}, {"name": "Schools", "url": "/schools/", "icon": "<path d=\"M3 10l9-5 9 5-9 5-9-5z\"/><path d=\"M7 12.5V17c0 1.2 2.2 2.5 5 2.5s5-1.3 5-2.5v-4.5\"/>"}, {"name": "Daycares", "url": "/childcare/", "icon": "<path d=\"M4 11l8-6.5 8 6.5\"/><path d=\"M6 9.5V20h12V9.5\"/><path d=\"M12 17.5s-3-1.8-3-3.7a1.5 1.5 0 013-.5 1.5 1.5 0 013 .5c0 1.9-3 3.7-3 3.7z\"/>"}, {"name": "Recipes", "url": "/recipes/", "icon": "<path d=\"M4 11h16a8 8 0 01-16 0z\"/><path d=\"M9 7.5c0-1.5 1.5-1.5 1.5-3M13.5 7.5c0-1.5 1.5-1.5 1.5-3\"/>"}, {"name": "Alerts", "url": "/app/", "icon": "<path d=\"M6 16.5V11a6 6 0 0112 0v5.5l1.5 1.5h-15z\"/><path d=\"M10 20.5a2 2 0 004 0\"/>"}], API = "", TEST = true;
  var d = document, root = d.documentElement, nav = navigator, path = location.pathname;
  var inApp = matchMedia('(display-mode: standalone)').matches || nav.standalone === true;
  var ios = /iPhone|iPad|iPod/.test(nav.userAgent) || (/Macintosh/.test(nav.userAgent) && nav.maxTouchPoints > 1);
  var android = /Android/.test(nav.userAgent);
  var insideOther = /Instagram|FBAN|FBAV|FB_IAB|Threads|Barcelona|Line\//.test(nav.userAgent);
  var $ = function (id) { return d.getElementById(id); };
  function el(tag, cls, text) { var x = d.createElement(tag); if (cls) x.className = cls; if (text) x.textContent = text; return x; }
  function show(id, on) { var x = $(id); if (x) x.hidden = !on; }
  function track(name, detail) { try { (window.dataLayer = window.dataLayer || []).push({ event: 'cta_click', cta_name: name, cta_location: inApp ? 'app' : 'web', cta_detail: detail || '', link_url: '', page_path: path }); } catch (e) {} }

  var ready = null;
  function worker() {   // registered once: inside the app, or when someone taps "Turn on alerts"
    if (!('serviceWorker' in nav)) return Promise.reject(new Error('no worker'));
    return ready || (ready = nav.serviceWorker.register('/sw.js', { scope: '/', updateViaCache: 'none' }).then(function () { return nav.serviceWorker.ready; }));
  }

  /* ---- saved copy: say so, plainly ---- */
  function clock(iso) {
    var t = new Date(iso), now = new Date(), h = t.toLocaleTimeString('en-CA', { hour: 'numeric', minute: '2-digit' });
    return t.toDateString() === now.toDateString() ? 'today at ' + h : t.toLocaleDateString('en-CA', { month: 'short', day: 'numeric' }) + ' at ' + h;
  }
  var saved = root.getAttribute('data-saved');
  if (saved) {
    var why = { offline: 'No signal.', slow: 'Slow connection.', down: "The site isn't answering." }[root.getAttribute('data-why')] || 'No signal.';
    var bar = el('div', 'app-saved'); bar.setAttribute('role', 'status');
    bar.appendChild(el('span', '', why + ' You\'re reading the copy saved ' + clock(saved).replace(/\.$/, '') + '.'));
    var again = el('button', '', 'Try again'); again.type = 'button'; again.onclick = function () { location.reload(); };
    bar.appendChild(again); d.body.insertBefore(bar, d.body.firstChild);
    addEventListener('online', function () { location.reload(); });
  }
  if (inApp) {
    d.addEventListener('error', function (e) { if (e.target && e.target.tagName === 'IMG' && (saved || !nav.onLine)) e.target.style.display = 'none'; }, true);
  }

  /* ---- inside the app ---- */
  if (inApp) {
    root.classList.add('in-app');
    var best = -1, len = 0;
    TABS.forEach(function (t, i) { if ((path === t.url || (t.url !== '/' && path.indexOf(t.url) === 0)) && t.url.length > len) { best = i; len = t.url.length; } });
    var tabs = el('nav', 'app-tabs'); tabs.setAttribute('aria-label', 'App');
    TABS.forEach(function (t, i) {
      var a = el('a'); a.href = t.url; if (i === best) a.setAttribute('aria-current', 'page');
      a.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + t.icon + '</svg>'; a.appendChild(el('span', '', t.name)); tabs.appendChild(a);
    });
    d.body.appendChild(tabs);
    if (nav.clearAppBadge) nav.clearAppBadge().catch(function () {});
    worker().then(function (r) {
      if (nav.connection && nav.connection.saveData) return;
      setTimeout(function () { r.active && r.active.postMessage('save'); }, 2500);
    }).catch(function () {});

    /* Phones keep an app open for days. When it comes back, check for newer stories instead of showing the old page. */
    var seen = null, checked = Date.now();
    var version = function () { return fetch('/data/app.json', { cache: 'no-store' }).then(function (r) { return r.json(); }).then(function (x) { return x.v; }); };
    version().then(function (v) { seen = v; }).catch(function () {});
    d.addEventListener('visibilitychange', function () {
      if (d.visibilityState !== 'visible') return;
      if (nav.clearAppBadge) nav.clearAppBadge().catch(function () {});
      if (Date.now() - checked < 900000) return;
      checked = Date.now();
      version().then(function (v) {
        if (seen === null) { seen = v; return; }
        if (v === seen) return;
        var hub = TABS.some(function (t) { return t.url === path; }) || path === '/';
        if (hub && scrollY < 300) return location.reload();
        if (d.querySelector('.app-new')) return;
        var b = el('a', 'app-new', 'New stories'); b.href = hub ? path : TABS[0].url;
        b.onclick = function (ev) { if (hub) { ev.preventDefault(); scrollTo(0, 0); location.reload(); } };
        d.body.appendChild(b);
      }).catch(function () {});
    });
  }

  /* ---- saved list on the no-signal page ---- */
  if ($('savedList') && 'caches' in window) {
    caches.open('nba-pages-1').then(function (c) {
      return c.keys().then(function (ks) {
        return Promise.all(ks.map(function (k) {
          return c.match(k).then(function (r) {
            return r.text().then(function (t) {
              var m = /<title>([^<]*)/.exec(t), title = new DOMParser().parseFromString(m ? m[1] : '', 'text/html').documentElement.textContent.replace(/ \| Nurtured by Aanchal$/, '');
              return { url: new URL(k.url).pathname, title: new URL(k.url).pathname === '/' ? 'Home page' : title, at: r.headers.get('x-saved-at') };
            });
          });
        }));
      });
    }).then(function (all) {
      all = all.filter(function (x) { return x.url.indexOf('/app/') !== 0; });
      if (!all.length) return;
      var rank = function (x) { var i = TABS.map(function (t) { return t.url; }).indexOf(x.url); return i < 0 ? 99 : i; };
      all.sort(function (a, b) { return rank(a) - rank(b) || (a.at < b.at ? 1 : -1); });
      show('savedNone', false); var ul = $('savedList');
      all.slice(0, 25).forEach(function (x) {
        var li = el('li'), a = el('a', '', x.title); a.href = x.url; li.appendChild(a); li.appendChild(el('small', '', 'Saved ' + clock(x.at))); ul.appendChild(li);
      });
    }).catch(function () {});
    if ($('retry')) $('retry').onclick = function () { location.reload(); };
    addEventListener('online', function () { location.reload(); });
  }

  /* ---- the /app/ page: install ---- */
  if ($('appInstall')) {
    var ask = null;
    show('howInApp', false);
    if (inApp) { show('appInstall', false); }
    else {
      show(insideOther ? 'stepsOther' : ios ? 'stepsIos' : android ? 'stepsAndroid' : 'stepsDesk', true);
      addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); ask = e; show('installBtn', true); });
      addEventListener('appinstalled', function () { track('app_installed', ''); show('installBtn', false); show('installDone', true); });
      $('installBtn').onclick = function () {
        if (!ask) return;
        track('app_install_tap', ''); ask.prompt(); ask.userChoice.then(function () { ask = null; show('installBtn', false); });
      };
    }
  }

  /* ---- the /app/ page: alerts ---- */
  if ($('alerts')) {
    var form = $('alertForm'), msg = $('alertMsg'), on = $('alertOn'), off = $('alertOff'), boxes = [].slice.call(form.querySelectorAll('input[name=topic]'));
    var picked = function () { return boxes.filter(function (b) { return b.checked; }).map(function (b) { return b.value; }); };
    var say = function (t, bad) { msg.textContent = t; msg.className = 'app-msg' + (bad ? ' bad' : ''); };
    var prefs = function () { return caches.open('nba-prefs').then(function (p) { return p.match('/alerts'); }).then(function (r) { return r ? r.json() : null; }); };
    var keep = function (a) { return caches.open('nba-prefs').then(function (p) { return a ? p.put('/alerts', new Response(JSON.stringify(a))) : p.delete('/alerts'); }); };
    var post = function (what, body) {
      return fetch(API + '/' + what, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) }).then(function (r) { if (!r.ok) throw new Error('server ' + r.status); return r.json(); });
    };
    var bytes = function (s) { var b = atob((s + '==='.slice((s.length + 3) % 4)).replace(/-/g, '+').replace(/_/g, '/')), a = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) a[i] = b.charCodeAt(i); return a; };
    var can = 'serviceWorker' in nav && 'Notification' in window && 'PushManager' in window;
    var isOn = false;
    var paint = function () {
      on.textContent = isOn ? 'Save my choices' : 'Turn on alerts'; off.hidden = !isOn;
      on.disabled = !picked().length || (isOn && !changed);
    };
    var changed = false;
    boxes.forEach(function (b) { b.onchange = function () { changed = true; say(''); paint(); }; });

    if (ios && !inApp) { show('alertForm', false); show('alertIos', true); }
    else if (!can || insideOther) { show('alertForm', false); show('alertCant', true); }
    else if (Notification.permission === 'denied') { show('alertForm', false); show('alertBlocked', true); }
    else prefs().then(function (a) {
      isOn = !!a && Notification.permission === 'granted';
      if (a) boxes.forEach(function (b) { b.checked = a.topics.indexOf(b.value) >= 0; });
      paint();
    }).catch(paint);
    paint();

    form.onsubmit = function (e) {
      e.preventDefault();
      var topics = picked(); if (!topics.length) return;
      on.disabled = true; say('One moment…');
      Notification.requestPermission().then(function (p) {       // only ever asked here, after a tap
        if (p !== 'granted') { say(p === 'denied' ? "Your phone is blocking alerts from this site. You can allow them in your phone's settings." : 'No problem, alerts are still off.', p === 'denied'); throw 0; }
        return worker();
      }).then(function (r) {
        if (!API) {
          if (!TEST) throw new Error('no server');
          return keep({ topics: topics, at: Date.now(), endpoint: '', key: '' }).then(function () {
            return r.showNotification('Nurtured by Aanchal', { body: "This is a sample. It's how an alert will look on your phone.", icon: '/assets/app/icon-192.png', badge: '/assets/app/badge-96.png', tag: 'sample', data: { url: '/news/' } });
          });
        }
        return fetch(API + '/key').then(function (x) { return x.json(); }).then(function (k) {
          return r.pushManager.getSubscription().then(function (s) { return s || r.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: bytes(k.key) }); }).then(function (s) {
            return prefs().then(function (a) { return post('save', { sub: s.toJSON(), topics: topics, old: a ? a.endpoint : null }); })
              .then(function () { return keep({ topics: topics, at: Date.now(), endpoint: s.endpoint, key: k.key }); });
          });
        });
      }).then(function () {
        track(isOn ? 'alerts_changed' : 'alerts_on', topics.join(','));
        say(isOn ? 'Saved.' : 'Alerts are on. You can change this here any time.'); isOn = true; changed = false; paint();
      }).catch(function (x) { if (x !== 0) say("That didn't work. Check your connection and try again.", true); paint(); });
    };
    off.onclick = function () {
      off.disabled = true;
      nav.serviceWorker.getRegistration('/').then(function (r) { return r && r.pushManager ? r.pushManager.getSubscription() : null; }).then(function (s) {
        return (API && s ? post('forget', { endpoint: s.endpoint }) : Promise.resolve()).then(function () { return s ? s.unsubscribe() : null; });
      }).then(function () { return keep(null); }).then(function () {
        track('alerts_off', ''); isOn = false; boxes.forEach(function (b) { b.checked = false; }); say('Alerts are off, and this phone is off our list.');
      }).catch(function () { say("That didn't work. Check your connection and try again.", true); }).then(function () { off.disabled = false; paint(); });
    };
  }
})();
