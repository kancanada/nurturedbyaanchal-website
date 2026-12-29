/* Schools hub (/schools/): one search box for school names, cities and home addresses, a list and a map.
   Rebuilt December 29, 2026 at Anuj's request. Data: /data/bc-schools-fsa.json (built by _tools/schools_data.py).
   Address suggestions come from the B.C. Address Geocoder. Nothing typed is saved or put in the page address. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var ROOT = $('tool'), Q = $('srA'), HITS = $('shHits'), NEAR = $('shNear'), VIEW = $('shView'), HOME = $('shHome'), MSG = $('srAMsg'), CLR = $('shClear');
  if (!ROOT || !Q || !window.SRW) return;
  var W = window.SR_WORDS, LOC = window.SR_LOCATORS || {}, D = null, S = [], byId = {}, bySlug = {}, CITIES = [], LAST = 'nba-school-city';
  var view = null, filt = 'all', opts = [], act = -1, map = null, layer = null, mapDead = false;
  var wide = matchMedia('(min-width:900px)');

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function norm(t) { return String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/['’.]/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }
  function km(a, b) { var r = Math.PI / 180, x = (b.lng - a.lng) * r * Math.cos((a.lat + b.lat) / 2 * r), y = (b.lat - a.lat) * r; return Math.sqrt(x * x + y * y) * 6371; }
  function kind(s) { return s.t === 'I' ? 'independent' : 'public'; }
  function tier(s) { var k = SRW.key(s); return k === 'wa' || k === 'a' ? 'up' : k === 'av' ? 'mid' : k === 'few' ? 'few' : 'low'; }
  function rate(s) { return SRW.few(s) ? '–' : s.rt.toFixed(1); }
  function tile(s) { return '<span class="sh-tile ' + tier(s) + '"><span class="sr-vh">' + (SRW.few(s) ? 'Too few students to rate' : 'Rated ') + '</span>' + rate(s) + '</span>'; }
  function ok(s) { return s.k12 || s.ol || SRW.few(s) ? 0 : 1; }

  // ---- data ----
  var waiting = [], loading = false;
  function load(fn) {
    if (D) { if (fn) fn(); return; }
    if (fn) waiting.push(fn);
    if (loading) return; loading = true;
    fetch(window.SR_DATA).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      D = d; S = d.schools; var n = {};
      S.forEach(function (s) { byId[s.id] = s; bySlug[s.slug] = s; s._n = norm(s.n); s._a = norm(s.a + ' ' + s.c); s._c = norm(s.c); if (!s.ol) n[s.c] = (n[s.c] || 0) + 1; });
      CITIES = Object.keys(n).map(function (c) { return {c: c, n: n[c], k: norm(c)}; }).sort(function (a, b) { return b.n - a.n; });
      var w = waiting; waiting = []; w.forEach(function (f) { f(); });
    }).catch(function () { loading = false; say('The school list couldn\'t load. Check your connection and try again.'); });
  }
  function say(t) { MSG.textContent = t; MSG.hidden = !t; }

  // ---- search as you type ----
  function typo(a, b) {
    var p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) { var n = [i]; for (j = 1; j <= b.length; j++) n[j] = Math.min(p[j] + 1, n[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = n; }
    return p[b.length];
  }
  function findSchools(n) {
    var out = [], ws = n.split(' ');
    S.forEach(function (s) {
      var at = (' ' + s._n).indexOf(' ' + n), k = at === 0 ? 0 : at > 0 ? 1 : s._a.indexOf(n) === 0 ? 2 : -1;
      if (k < 0 && ws.length > 1) { var hay = ' ' + s._n + ' ' + s._c; if (ws.every(function (w) { return hay.indexOf(' ' + w) > -1; })) k = 2; }
      if (k >= 0) out.push([k, s]);
    });
    return out.sort(function (a, b) { return a[0] - b[0] || a[1].n.localeCompare(b[1].n); }).map(function (x) { return x[1]; });
  }
  function closeNames(n) {
    var out = [], max = n.length > 6 ? 2 : 1;
    S.forEach(function (s) { var d = Math.min.apply(null, s._n.split(' ').map(function (w) { return typo(n, w.slice(0, Math.max(n.length, 4))); })); if (d <= max) out.push([d, s]); });
    return out.sort(function (a, b) { return a[0] - b[0] || a[1].n.localeCompare(b[1].n); }).map(function (x) { return x[1]; });
  }
  function mark(t, q) { var i = t.toLowerCase().indexOf(q.toLowerCase()); return i < 0 ? esc(t) : esc(t.slice(0, i)) + '<mark>' + esc(t.slice(i, i + q.length)) + '</mark>' + esc(t.slice(i + q.length)); }

  var PIN = '<svg class="sh-pin" aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 21s7-6.2 7-11.500a7 7 0 0 0-14 0C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>';
  var geoTimer, geoSeq = 0, places = [], placesFor = '', geoBusy = false;
  function geo(q, max, cb) {
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?autoComplete=true&minScore=50&maxResults=' + max + '&addressString=' + encodeURIComponent(q))
      .then(function (r) { return r.json(); }).then(function (g) {
        var num = (q.match(/^\s*(?:\d+\s*-\s*)?(\d+)/) || [])[1], seen = {};
        cb((g.features || []).filter(function (f) {
          var p = f.properties, a = p.fullAddress;
          if (!f.geometry || seen[a]) return false; seen[a] = 1;
          if (/^(PROVINCE|LOCALITY)$/.test(p.matchPrecision)) return false;
          if (/^UNIT\b/i.test(a) && !/unit|#/i.test(q)) return false;
          return num ? String(p.civicNumber) === num || new RegExp('\\b' + num + '\\b').test(a) : p.score >= 60;
        }).map(function (f) { return {label: f.properties.fullAddress.replace(/, BC$/, ''), city: f.properties.localityName || '', lat: f.geometry.coordinates[1], lng: f.geometry.coordinates[0]}; }));
      }).catch(function () { cb(null); });
  }
  function draw() {
    var q = Q.value.trim(), n = norm(q), h = '';
    CLR.hidden = !Q.value; opts = []; act = -1; Q.removeAttribute('aria-activedescendant');
    ROOT.classList.toggle('is-typing', !!n);
    Q.setAttribute('aria-expanded', !!n);
    if (!n) { HITS.innerHTML = ''; HITS.hidden = NEAR.hidden = true; return; }
    if (!D) { HITS.hidden = false; HITS.innerHTML = '<li class="sh-none" role="presentation">Loading schools...</li>'; load(draw); return; }
    var addrLike = /^\d+[\s-]+\S/.test(q), list = findSchools(n);
    var towns = n.length < 2 ? [] : CITIES.filter(function (c) { return c.k.indexOf(n) === 0; }).slice(0, 2);
    var pl = placesFor === q ? places : [];
    if (!list.length && !towns.length && !pl.length && n.length > 3 && !/\d/.test(n)) list = closeNames(n);
    var rows = list.slice(0, 8).map(function (s) { return {t: 's', s: s}; }), tr = towns.map(function (c) { return {t: 'c', c: c}; });
    opts = pl.map(function (p) { return {t: 'p', p: p}; }).concat(n.length > 3 || !rows.length ? tr.concat(rows) : rows.concat(tr));
    h = opts.map(function (o, i) {
      var a = o.t === 's' ? [mark(o.s.n, q), esc((o.s.ol ? 'Online school' : o.s.a + ', ' + o.s.c)), tile(o.s)] :
              o.t === 'c' ? [mark(o.c.c, q), o.c.n === 1 ? '1 school' : 'All ' + o.c.n + ' schools', PIN] : [mark(o.p.label, q), 'Show schools near this address', PIN];
      return '<li role="option" id="shO' + i + '" data-i="' + i + '" aria-selected="false"><span class="sh-rt"><b>' + a[0] + '</b><small>' + a[1] + '</small></span>' + a[2] + '</li>';
    }).join('');
    if (!opts.length) h = '<li class="sh-none" role="presentation">' + (geoBusy ? 'Looking up that address...' : addrLike ? 'No match. Try adding the city, like "123 Main St, Burnaby".' : 'No match. For an address, start with the street number.') + '</li>';
    HITS.innerHTML = h; HITS.hidden = false;
    var one = list.length === 1 && list[0].lat != null && !pl.length ? list[0] : null;
    NEAR.hidden = !one;
    NEAR.innerHTML = one ? '<h2>Near ' + esc(one.n) + '</h2><ul class="sh-list">' + around(one, one.id).slice(0, 5).map(row).join('') + '</ul>' : '';
  }
  function onType() {
    say(''); clearTimeout(geoTimer); geoSeq++; geoBusy = false;
    var q = Q.value.trim(), n = norm(q);
    var want = /^\d+[\s-]+\S{2}/.test(q) || (n.length > 5 && D && !findSchools(n).length && !CITIES.some(function (c) { return c.k.indexOf(n) === 0; }));
    if (want) {
      geoBusy = true; var id = geoSeq;
      geoTimer = setTimeout(function () { geo(q, 6, function (r) { if (id !== geoSeq) return; geoBusy = false; places = (r || []).slice(0, 5); placesFor = q; draw(); if (r === null && !opts.length) say('Address search isn\'t working right now. Try a school name or city.'); }); }, 200);
    }
    draw();
  }
  function move(d) {
    if (!opts.length) return; var old = $('shO' + act); if (old) old.setAttribute('aria-selected', 'false');
    act = (act + d + opts.length) % opts.length; var el = $('shO' + act); el.setAttribute('aria-selected', 'true'); el.scrollIntoView({block: 'nearest'}); Q.setAttribute('aria-activedescendant', 'shO' + act);
  }
  function pick(o) {
    if (o.t === 's') go({school: o.s.slug}); else if (o.t === 'c') go({city: o.c.c}); else go({near: o.p});
  }
  function submit() {
    var q = Q.value.trim(); if (!q) { Q.focus(); return; }
    load(function () {
      if (opts.length && !geoBusy) { pick(opts[Math.max(act, 0)]); return; }
      if (act > -1) { pick(opts[act]); return; }
      geoSeq++; clearTimeout(geoTimer);
      geo(q, 3, function (r) {
        geoBusy = false; if (r && r.length) { go({near: r[0]}); return; }
        places = []; placesFor = q; draw(); if (opts.length) pick(opts[0]);
      });
    });
  }

  // ---- lists ----
  function row(s) {
    var all = view && view.all, bits = [all ? s.c : null, all ? '#' + s.r.toLocaleString() + ' in B.C.' : null, s._d != null ? s._d.toFixed(1) + ' km' : null, s.ol ? 'online' : null, kind(s), s.fi ? 'French immersion' : null, s.k12 ? 'includes secondary grades' : null, SRW.few(s) ? 'too few students to rate' : null, s.full ? 'full for 2026-27' : null].filter(Boolean).join(', ');
    return '<li><a href="/schools/' + s.slug + '/" data-school="' + s.slug + '"><span class="sh-rt"><b>' + esc(s.n) + '</b><small>' + bits.charAt(0).toUpperCase() + bits.slice(1) + '</small></span>' + tile(s) + '</a></li>';
  }
  function around(pt, skip) {
    S.forEach(function (s) { s._d = s.lat == null ? null : km(pt, s); });
    return S.filter(function (s) { return s.lat != null && !s.ol && s.id !== skip; }).sort(function (a, b) { return a._d - b._d; });
  }
  function passes(s) { return filt === 'all' || (filt === 'fi' ? s.fi : s.t === filt); }
  function byBest(a, b) { return ok(b) - ok(a) || b.s - a.s; }
  function chips() {
    return '<div class="sh-chips" role="group" aria-label="Filter schools">' + [['all', 'All'], ['P', 'Public'], ['I', 'Independent'], ['fi', 'French immersion']].map(function (f) {
      return '<button type="button" class="sr-chip" data-f="' + f[0] + '" aria-pressed="' + (filt === f[0]) + '">' + f[1] + '</button>'; }).join('') + '</div>';
  }
  // lists load themselves: a city shows every school at once, longer lists add 50 more as you near the end
  var queue = [], watcher = null;
  function listHtml(list, step) {
    var l = list.filter(passes); queue = l.slice(step || l.length);
    return l.length ? '<ul class="sh-list" id="shList">' + l.slice(0, step || l.length).map(row).join('') + '</ul>' + (queue.length ? '<button type="button" class="sh-more" id="shMore" data-more>Show more schools</button>' : '') : '<p class="sh-note">No schools match this filter.</p>';
  }
  function more() {
    var ul = $('shList'), b = $('shMore'); if (!ul || !queue.length) return;
    ul.insertAdjacentHTML('beforeend', queue.splice(0, 50).map(row).join(''));
    if (!queue.length && b) b.remove(); else watch();
  }
  function watch() {
    if (watcher) watcher.disconnect(); var b = $('shMore'); if (!b || !window.IntersectionObserver) return;
    watcher = new IntersectionObserver(function (e) { if (e[0].isIntersecting) more(); }, {rootMargin: '1200px'}); watcher.observe(b);
  }

  // ---- views: home, a city, a school, an address ----
  var plotted = [];
  function render() {
    var h = '', list, v = view; ROOT.classList.toggle('has-view', !!v); HOME.hidden = !!v; VIEW.hidden = !v;
    if (!v) { VIEW.innerHTML = ''; plotted = []; plot(); return; }
    var back = '<button type="button" class="sh-back" data-home>All cities</button>';
    if (v.all) {
      S.forEach(function (s) { s._d = null; });
      list = S.slice().sort(byBest);
      h = back + '<h2 class="sh-h" tabindex="-1">All ' + S.length.toLocaleString() + ' B.C. schools, best rated first</h2>' + '<p class="sh-note">Online schools, schools with secondary grades and schools where few students were tested come last, so some rank numbers are skipped.</p>' + chips() + listHtml(list, 50);
      plotted = list.filter(passes).slice(0, 150);
    } else if (v.city) {
      S.forEach(function (s) { s._d = null; });
      list = S.filter(function (s) { return s.c === v.city && !s.ol; }).sort(byBest);
      var cs = [].filter.call(document.querySelectorAll('.sh-az a'), function (a) { return a.textContent === v.city; })[0], url = cs ? cs.getAttribute('href') : null;
      h = back + '<h2 class="sh-h" tabindex="-1">Best rated in ' + esc(v.city) + '</h2>' + chips() + listHtml(list) + (url ? '<p class="sh-note"><a href="' + url + '">More about schools in ' + esc(v.city) + '</a></p>' : '');
      plotted = list.filter(passes).slice(0, 150);
    } else if (v.school) {
      var s = bySlug[v.school], near = s.lat == null || s.ol ? [] : around(s, s.id); s._d = null;
      h = back + '<h2 class="sh-h sh-big" tabindex="-1">' + esc(s.n) + '</h2><p class="sh-addr">' + esc(s.ol ? 'Online school' : s.a + ', ' + s.c) + '<br>' + (s.t === 'I' ? 'Independent school' : 'Public school') + (s.fi ? ', French immersion' : '') + (s.full ? ', full for 2026-27' : '') + '</p>' +
        '<div class="sh-score"><span class="sh-num">' + rate(s) + '</span><span><b>' + esc(SRW.few(s) ? 'Not rated' : W.chip[SRW.key(s)]) + '</b>' + (SRW.few(s) ? 'Too few students wrote the tests to rate this school fairly' : 'out of 10, on B.C. reading and math tests') + '</span></div>' +
        (SRW.low(s) && !SRW.few(s) ? '<p class="sh-note">Only ' + s.p + '% of students wrote the tests, so treat this rating with care.</p>' : '') +
        '<div class="sh-two"><a class="sh-btn" href="/schools/' + s.slug + '/">Full details</a><a class="sh-btn line" href="/schools/compare/?ids=' + s.id + '" data-compare="' + s.id + '">Compare</a></div>' +
        (near.length ? '<h3 class="sh-h3">Schools nearby</h3><ul class="sh-list">' + near.slice(0, 8).map(row).join('') + '</ul>' : '');
      plotted = s.lat == null ? [] : [s].concat(near.slice(0, 8));
    } else {
      list = around(v.near, '');
      h = back + '<h2 class="sh-h" tabindex="-1">Schools near ' + esc(v.near.label || 'you') + '</h2><div id="shCatch">' + (v.catchHtml || '') + '</div>' + chips() + listHtml(list, 50);
      plotted = list.filter(passes).slice(0, 25);
      if (!v.catchHtml) catchment(v);
    }
    VIEW.innerHTML = h + '<button type="button" class="sh-mapbtn" id="srMapBtn" aria-expanded="' + ROOT.classList.contains('show-map') + '">' + (ROOT.classList.contains('show-map') ? 'Hide map' : 'Map') + '</button>';
    watch(); plot();
  }
  function clean(v) { return v.all ? '?list=all' : v.city ? '?city=' + encodeURIComponent(v.city).replace(/%20/g, '+') : v.school ? '?school=' + v.school : ''; }
  // remember how far down the list someone was, so Back returns them to the same school
  try { history.scrollRestoration = 'manual'; } catch (e) {}
  function keep() { try { var ul = $('shList'); history.replaceState({sh: view, y: Math.round(scrollY), n: ul ? ul.children.length : 0}, ''); } catch (e) {} }
  function restore(st) { if (!st || !st.y) return; var ul = $('shList'), n = 0; while (ul && queue.length && ul.children.length < st.n && n++ < 40) more(); scrollTo({top: st.y, behavior: 'instant'}); }
  addEventListener('pagehide', keep);
  function go(v, how) {
    if (!how) keep();
    view = v; filt = 'all'; if (!wide.matches) ROOT.classList.remove('show-map'); clearTimeout(geoTimer); geoSeq++; geoBusy = false; Q.value = ''; draw(); say('');
    if (v && v.city) try { localStorage.setItem(LAST, v.city); } catch (e) {}
    if (how !== 'pop') try { history[how === 'first' ? 'replaceState' : 'pushState']({sh: v}, '', location.pathname + (v ? clean(v) : '')); } catch (e) {}
    render();
    if (how) return;
    Q.blur(); var h = v ? VIEW.querySelector('.sh-h') : null; if (h) h.focus({preventScroll: true});
    var y = ROOT.getBoundingClientRect().top; if (y < 0 || !wide.matches) ROOT.scrollIntoView({block: 'start'});
  }
  addEventListener('popstate', function (e) { var v = e.state && e.state.sh; load(function () { go(valid(v) ? v : null, 'pop'); if (e.state && e.state.y) restore(e.state); else scrollTo({top: 0, behavior: 'instant'}); }); });
  function valid(v) { return v && (v.all || v.near || (v.school && bySlug[v.school]) || (v.city && CITIES.some(function (c) { return c.c === v.city; }))); }

  // ---- catchment school (Vancouver and Surrey publish boundary files) ----
  function inRing(p, r) { var x = p[0], y = p[1], c = false; for (var i = 0, j = r.length - 1; i < r.length; j = i++) if ((r[i][1] > y) !== (r[j][1] > y) && x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) c = !c; return c; }
  function inPoly(p, g) { var ps = g.type === 'Polygon' ? [g.coordinates] : g.type === 'MultiPolygon' ? g.coordinates : []; return ps.some(function (a) { return inRing(p, a[0]) && !a.slice(1).some(function (h) { return inRing(p, h); }); }); }
  var CF = {
    '36': {file: '/data/catchments/surrey-elementary.geojson', who: 'Surrey Schools', src: 'Boundaries: contains information licensed under the Open Government Licence – City of Surrey.'},
    '39': {file: '/data/catchments/vancouver-elementary.geojson', who: 'the Vancouver School Board', src: 'Boundaries: Vancouver School Board, 2026.'}
  };
  function catchment(v) {
    var near = around(v.near, '').filter(function (s) { return s.t === 'P'; })[0];
    var dn = /^surrey$/i.test(v.near.city) ? '36' : /^vancouver$/i.test(v.near.city) ? '39' : near && near.dn ? String(parseInt(near.dn, 10)) : '';
    var cf = CF[dn], url = LOC[dn] || '/schools/guides/catchment-and-cross-boundary/';
    function put(h) { v.catchHtml = h; if (view === v && $('shCatch')) $('shCatch').innerHTML = h; }
    var plain = '<p class="sh-note">The closest school isn\'t always your catchment school. <a href="' + esc(url) + '">Check your catchment</a></p>';
    if (!cf) { put(plain); return; }
    fetch(cf.file).then(function (r) { return r.json(); }).then(function (g) {
      var hit = g.features.filter(function (f) { return inPoly([v.near.lng, v.near.lat], f.geometry); })[0];
      if (!hit) { put(plain); return; }
      var s = hit.properties.id && byId[hit.properties.id], nm = String(hit.properties.SCHOOL_NAME || '');
      if (s) s._d = km(v.near, s);
      v.shape = hit;
      put('<div class="sh-catch"><h3>Your catchment school</h3>' + (s ? '<ul class="sh-list">' + row(s) + '</ul>' : '<p><b>' + esc(nm === nm.toUpperCase() ? nm.toLowerCase().replace(/\b[a-z]/g, function (c) { return c.toUpperCase(); }) : nm) + '</b></p>') +
        '<p>Boundaries change, and living here doesn\'t guarantee a spot. <a href="' + esc(url) + '">Confirm with ' + cf.who + '</a></p><p class="sh-src">' + cf.src + '</p></div>');
      if (view === v) plot();
    }).catch(function () { put(plain); });
  }

  // ---- map: beside the list on wide screens, behind a button on phones; hides itself if it can't load ----
  function noMap() { mapDead = true; ROOT.classList.add('no-map'); ROOT.classList.remove('show-map'); }
  var lf = null;
  function withLeaflet(fn) {
    if (window.L && L.map) { fn(); return; }
    if (lf) { lf.push(fn); return; } lf = [fn];
    var c = document.createElement('link'); c.rel = 'stylesheet'; c.href = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css'; document.head.appendChild(c);
    var j = document.createElement('script'); j.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    j.onload = function () { var w = lf; lf = null; w.forEach(function (f) { f(); }); }; j.onerror = noMap; document.head.appendChild(j);
  }
  function mapOn() { return !mapDead && (wide.matches || ROOT.classList.contains('show-map')); }
  function plot() {
    if (!mapOn()) return;
    if (!D) { load(plot); return; }
    withLeaflet(function () {
      if (!map) {
        map = L.map('srMap', {scrollWheelZoom: false}).setView([49.2, -122.95], 10);
        NBA_BASE(map, noMap, cityNames);
        layer = L.layerGroup().addTo(map); map.on('zoomend', spread);
      }
      map.invalidateSize(); layer.clearLayers(); var pts = [];
      if (!view) {
        HOME.querySelectorAll('a[data-city]').forEach(function (a) {
          var c = a.dataset.city; if (c === 'Victoria' || c === 'Kelowna') return;
          var l = S.filter(function (s) { return s.c === c && s.lat != null && !s.ol; }); if (!l.length) return;
          var p = [0, 1].map(function (k) { var v = l.map(function (s) { return k ? s.lng : s.lat; }).sort(function (x, y) { return x - y; }); return v[v.length >> 1]; });
          L.marker(p, {title: c, icon: L.divIcon({className: 'sh-mk', iconSize: [0, 0], html: '<span class="sh-mkc">' + esc(c) + '</span>'})}).on('click', function () { go({city: c}); }).addTo(layer); pts.push(p);
        });
      } else {
        plotted.slice().reverse().forEach(function (s) {
          if (s.lat == null) return; var here = view.school === s.slug;
          L.marker([s.lat, s.lng], {title: s.n + ', ' + (SRW.few(s) ? 'not rated' : s.rt.toFixed(1)), rank: here ? 1000 : SRW.few(s) ? -1 : s.rt, icon: L.divIcon({className: 'sh-mk', iconSize: [0, 0], html: '<span class="sh-mkr ' + tier(s) + (here ? ' here' : '') + '">' + rate(s) + '</span>'})})
            .on('click', function () { go({school: s.slug}); }).addTo(layer); pts.push([s.lat, s.lng]);
        });
        if (view.near) {
          if (view.shape) L.geoJSON(view.shape, {interactive: false, style: {color: '#1F4D3A', weight: 2, fillColor: '#DCE8A4', fillOpacity: .3}}).addTo(layer);
          L.circleMarker([view.near.lat, view.near.lng], {radius: 9, weight: 3, color: '#141414', fillColor: '#fff', fillOpacity: 1}).bindTooltip(view.near.label ? 'This address' : 'You are here').addTo(layer);
          pts = pts.slice(-10); pts.push([view.near.lat, view.near.lng]);
        }
      }
      if (pts.length) map.fitBounds(pts, {padding: [44, 44], maxZoom: 15, animate: false}); spread(); cityNames();
    });
  }

  function cityNames() {   // the home view has a pin for each city, so the map's own city names would double up
    var g = map.nbaGl; if (!g) return;
    ['label_city', 'label_city_capital'].forEach(function (id) { if (g.getLayer(id)) g.setLayoutProperty(id, 'visibility', view ? 'visible' : 'none'); });
  }
  function spread() {   // pins that would cover each other shrink to dots; zooming in opens them up
    var kept = [], ms = []; layer.eachLayer(function (m) { if (m.getElement && m.getElement() && m.getElement().querySelector('.sh-mkr')) ms.push(m); });
    ms.sort(function (a, b) { return b.options.rank - a.options.rank; }).forEach(function (m) {
      var p = map.latLngToLayerPoint(m.getLatLng()), hit = kept.some(function (k) { return Math.abs(k.x - p.x) < 43 && Math.abs(k.y - p.y) < 33; });
      m.getElement().firstChild.classList.toggle('dot', hit); m.setZIndexOffset(hit ? 0 : 5000); if (!hit) kept.push(p);
    });
  }

  // ---- events ----
  Q.addEventListener('focus', function () { load(); }, {once: true});
  Q.addEventListener('input', onType);
  Q.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown') { e.preventDefault(); move(1); } else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
    else if (e.key === 'Escape' && Q.value) { e.preventDefault(); Q.value = ''; onType(); }
  });
  $('srAForm').addEventListener('submit', function (e) { e.preventDefault(); submit(); });
  CLR.onclick = function () { Q.value = ''; onType(); Q.focus(); };
  HITS.addEventListener('mousedown', function (e) { e.preventDefault(); });
  HITS.addEventListener('click', function (e) { var l = e.target.closest('[data-i]'); if (l) pick(opts[+l.dataset.i]); });
  ROOT.addEventListener('click', function (e) {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return; var t = e.target, a;
    if ((a = t.closest('a[data-school]'))) { e.preventDefault(); load(function () { go({school: a.dataset.school}); }); }
    else if ((a = t.closest('a[data-city]'))) { e.preventDefault(); load(function () { go({city: a.dataset.city}); }); }
    else if (t.closest('[data-home]')) { try { localStorage.removeItem(LAST); } catch (x) {} go(null); }
    else if ((a = t.closest('.sr-chip[data-f]'))) { filt = a.dataset.f; render(); var f = VIEW.querySelector('.sr-chip[data-f="' + filt + '"]'); if (f) f.focus({preventScroll: true}); }
    else if (t.closest('[data-more]')) more();
    else if (t.closest('[data-all]')) { e.preventDefault(); load(function () { go({all: true}); }); }
    else if ((a = t.closest('[data-compare]'))) {   // add to the shared compare list (up to 3) and open it
      var ids = []; try { ids = JSON.parse(localStorage.getItem('nba-cmp') || '[]') || []; } catch (x) {}
      var id = a.dataset.compare; ids = ids.filter(function (i) { return i !== id; }).slice(-2).concat(id); a.href = '/schools/compare/?ids=' + ids.join(',');
    }
    else if (t.closest('#srMapBtn')) {
      var on = ROOT.classList.toggle('show-map'), b = $('srMapBtn'); b.textContent = on ? 'Hide map' : 'Map'; b.setAttribute('aria-expanded', on);
      if (on) { plot(); $('srMap').scrollIntoView({block: 'nearest'}); }
    }
  });
  document.addEventListener('click', function (e) { if (Q.value && wide.matches && !e.target.closest('#srAForm,#shHits')) { Q.value = ''; onType(); } });
  document.querySelectorAll('.sh-near').forEach(function (nb) { nb.onclick = nearMe; });
  function nearMe() {
    var b = this, l = b.querySelector('span') || b, old = l.textContent; if (!navigator.geolocation) { say('Your browser can\'t share your location. Type your address instead.'); return; }
    l.textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (p) { l.textContent = old; load(function () { go({near: {label: '', city: '', lat: p.coords.latitude, lng: p.coords.longitude}}); }); },
      function () { l.textContent = old; say('Your browser blocked your location. Type your address instead.'); }, {timeout: 10000, maximumAge: 600000});
  }
  if (wide.addEventListener) wide.addEventListener('change', plot);

  // ---- first view: a shared link, else the city this person picked last time, else home ----
  var p = new URLSearchParams(location.search), h = location.hash.match(/^#school-(\w+)/), last = null;
  try { last = localStorage.getItem(LAST); } catch (e) {}
  var hs = history.state, st = hs && hs.sh;
  function boot() {
    if (st || p.get('list') === 'all' || p.get('city') || p.get('school') || h || (last && !location.hash && !p.get('q'))) load(function () {
      var c = p.get('city'), v = st || (h && byId[h[1]] ? {school: byId[h[1]].slug} : p.get('school') ? {school: p.get('school')} : p.get('list') === 'all' ? {all: true} : {city: c || last});
      if (valid(v)) { go(v, st ? 'pop' : 'first'); if (st) restore(hs); } else plot();
    });
    else if (p.get('q')) { Q.value = p.get('q'); onType(); plot(); }
    else if (wide.matches) (window.requestIdleCallback || setTimeout)(plot);
    else (window.requestIdleCallback || setTimeout)(function () { load(); });
  }
  boot();
})();
