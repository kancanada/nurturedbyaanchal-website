/* Cookie choices (Jan 1, 2027; Anuj: "Add both"). The ONLY place that may load visit counting, ad code, Instagram or YouTube.
   - Nothing below loads until the reader presses Accept. "No thanks" and no answer both mean it stays off.
   - The choice is kept in this browser for 12 months (localStorage "nba-cookies"), then we ask again.
   - "Cookie choices" in the footer (any button with data-cookie-choices) opens the bar again. Changing to "No thanks" stops
     Google on the spot, deletes the cookies it left on this site and reloads the page without it.
   - A single Instagram post or video can be opened with its own button without saying yes to the rest.
   New tracker, pixel or embed? Load it from start() or an embed function here, never from a page. check_site.py enforces it. */
(function () {
  var KEY = 'nba-cookies', VERSION = 1, YEAR = 365 * 864e5, GTM = 'GTM-WCXZNB4X';
  var me = document.currentScript, ADS = me && me.getAttribute('data-ads');
  var html = document.documentElement, bar = null, opener = null, started = false, memory = null;

  function read() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (c && c.v === VERSION && Date.now() - c.t < YEAR && (c.c === 'yes' || c.c === 'no')) return c.c;
      return null;
    } catch (e) { return memory; }   // storage blocked: the answer lasts for this page only
  }
  function save(c) {
    memory = c;
    try { localStorage.setItem(KEY, JSON.stringify({ v: VERSION, c: c, t: Date.now() })); } catch (e) {}
  }
  function load(src, cross) {
    var s = document.createElement('script');
    s.async = true; s.src = src; if (cross) s.crossOrigin = 'anonymous';
    document.head.appendChild(s);
    return s;
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  /* ---------- Google: only after Accept ---------- */
  function start() {
    if (started) return;
    started = true;
    var dl = window.dataLayer = window.dataLayer || [];
    dl.length = 0;                                    // anything clicked before the yes is thrown away, never sent
    function gtag() { dl.push(arguments); }
    var on = { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' };
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' });
    gtag('consent', 'update', on);
    gtag('js', new Date());
    load('https://www.googletagmanager.com/gtm.js?id=' + GTM);
    if (ADS) load('https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADS, true);
  }
  // Turns Google Analytics off in this open page, then removes what Google stored for this site.
  function stop() {
    document.cookie.split(';').forEach(function (c) {
      var m = /^_ga_([A-Z0-9]+)$/.exec(c.split('=')[0].trim());
      if (m) window['ga-disable-G-' + m[1]] = true;
    });
    sweep();
  }
  function sweep() {
    var host = location.hostname, homes = ['', host, '.' + host, '.' + host.replace(/^www\./, '')];
    document.cookie.split(';').forEach(function (c) {
      var name = c.split('=')[0].trim();
      if (!/^(_ga|_gid|_gat|_gcl_|_dc_gtm_|__gads|__gpi|__eoi|FCCDCF|FCNEC)/.test(name)) return;
      homes.forEach(function (d) { document.cookie = name + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (d ? '; domain=' + d : ''); });
    });
    try { Object.keys(localStorage).forEach(function (k) { if (/^(google_|goog_|_gcl_)/.test(k)) localStorage.removeItem(k); }); } catch (e) {}
  }

  /* ---------- Instagram posts and YouTube videos ---------- */
  function showIg(q) {
    var hold = q.parentNode.querySelector('.ck-hold');
    if (hold) hold.remove();
    q.classList.remove('ig-hold'); q.classList.add('instagram-media');
    if (window.instgrm && window.instgrm.Embeds) window.instgrm.Embeds.process();
    else if (!document.getElementById('ig-js')) load('https://www.instagram.com/embed.js').id = 'ig-js';
  }
  function showYt(box, play) {
    var f = el('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + box.getAttribute('data-yt') + (play ? '?autoplay=1' : '');
    f.title = box.getAttribute('data-title') || 'Video';
    f.loading = 'lazy'; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.allowFullscreen = true;
    box.textContent = ''; box.classList.remove('ck-wait'); box.appendChild(f);
    if (play) f.focus();
  }
  function hold(label, note, go) {
    var d = el('div', 'ck-hold'), b = el('button', 'btn', label);
    b.type = 'button'; b.addEventListener('click', go);
    d.appendChild(b); d.appendChild(el('p', '', note));
    return d;
  }
  function embeds(yes) {
    document.querySelectorAll('blockquote.instagram-media, blockquote.ig-hold').forEach(function (q) {
      if (q.classList.contains('instagram-media') && q.hasAttribute('data-ck')) return;   // already open
      if (yes) { q.setAttribute('data-ck', '1'); return showIg(q); }
      if (q.classList.contains('ig-hold')) return;
      q.classList.remove('instagram-media'); q.classList.add('ig-hold');
      q.parentNode.appendChild(hold('Show it here', 'This loads from Instagram, which can set its own cookies.', function () { q.setAttribute('data-ck', '1'); showIg(q); }));
    });
    document.querySelectorAll('.yt[data-yt]').forEach(function (y) {
      if (y.querySelector('iframe')) return;
      if (yes) return showYt(y, false);
      if (y.classList.contains('ck-wait')) return;
      y.textContent = ''; y.classList.add('ck-wait');
      y.appendChild(hold('Play the video', 'This loads from YouTube, which can set its own cookies.', function () { showYt(y, true); }));
    });
  }

  /* ---------- the bar ---------- */
  function size() { if (bar) html.style.setProperty('--ck-h', bar.offsetHeight + 'px'); }
  function close() {
    if (!bar) return;
    bar.remove(); bar = null;
    html.classList.remove('ck-open');
    window.removeEventListener('resize', size);
    if (opener) { opener.focus({ preventScroll: true }); opener = null; }
  }
  function choose(c) {
    var was = read();
    save(c);
    if (c === 'yes') { close(); start(); embeds(true); return; }
    stop();
    if (started || was === 'yes') { location.reload(); return; }   // Google is running in this page: start again without it
    close();
  }
  function open(from) {
    if (bar) { bar.focus(); return; }
    opener = from || null;
    var now = read();
    bar = el('div', 'ckbar');
    bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Cookie choices'); bar.tabIndex = -1;
    var t = el('div', 'ck-txt'), p = el('p'), strong = el('strong', '', 'Are cookies OK? ');
    p.appendChild(strong);
    p.appendChild(document.createTextNode('If you accept, Google counts visits and may show ads, and Instagram posts and videos load by themselves. '));
    var a = el('a', '', 'Privacy policy'); a.href = '/privacy/#cookies'; p.appendChild(a);
    t.appendChild(p);
    if (from) t.appendChild(el('p', 'ck-now', now === 'yes' ? 'Your choice now: Accept. Cookies are on.' : now === 'no' ? 'Your choice now: No thanks. Cookies are off.' : 'You haven\u2019t chosen yet, so cookies are off.'));
    var b = el('div', 'ck-btns');
    [['No thanks', 'no'], ['Accept', 'yes']].forEach(function (x) {
      var k = el('button', 'ck-btn', x[0]); k.type = 'button';
      k.addEventListener('click', function () { choose(x[1]); });
      b.appendChild(k);
    });
    bar.appendChild(t); bar.appendChild(b);
    bar.addEventListener('keydown', function (e) { if (e.key === 'Escape' && read()) close(); });
    document.body.insertBefore(bar, document.body.firstChild);   // first in reading order, so it is easy to reach by keyboard
    html.classList.add('ck-open'); size();
    window.addEventListener('resize', size);
    if (from) bar.focus({ preventScroll: true });
  }

  var choice = read();
  if (choice === 'yes') start(); else sweep();     // also clears cookies left from before this bar existed
  embeds(choice === 'yes');
  document.querySelectorAll('[data-cookie-choices]').forEach(function (b) {
    b.hidden = false;
    b.addEventListener('click', function () { open(b); });
  });
  if (!choice) open();

  // The same choice everywhere: another tab, or a page the Back button brings out of memory.
  function sync() {
    var c = read();
    if (started && c !== 'yes') { stop(); location.reload(); }
    else if (!started && c === 'yes') { close(); start(); embeds(true); }
    else if (c && bar && !opener) close();
  }
  window.addEventListener('storage', function (e) { if (e.key === KEY || e.key === null) sync(); });
  window.addEventListener('pageshow', function (e) { if (e.persisted) sync(); });
})();
