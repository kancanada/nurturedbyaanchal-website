/* B.C. doctor and walk-in clinic finder (Claude, Dec 22, 2026). Data: /data/doctors-finder.json, made from
   HealthLink BC's open data by _tools/doctors.py. Address search uses the B.C. Address Geocoder, like the
   schools and child care finders. "Open now" is worked out from the clinic's listed usual hours in Vancouver time. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var TOOL = $('tool'); if (!TOOL || !$('drList')) return;
  var LIST = $('drList'), MORE = $('drMore'), COUNT = $('drCount'), CITY = $('drCity'), Q = $('drQ'), LANG = $('drLang'), ER = $('drEr'), AMSG = $('drAMsg'), ERN = $('drErNear');
  var D = null, ROWS = [], ERS = [], me = null, shown = 20, map = null, layer = null, loading = false, lfWait = null, filt = {};
  var DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], DL = {Mon: 'Monday', Tue: 'Tuesday', Wed: 'Wednesday', Thu: 'Thursday', Fri: 'Friday', Sat: 'Saturday', Sun: 'Sunday'};
  var MODE = {walk: 'Walk in', appt: 'Book a same-day visit', phone: 'Phone or video only', varies: 'Call to check'};
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function km(a, b) { var R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dn = (b.lng - a.lng) * r;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dn / 2) * Math.sin(dn / 2); return 2 * R * Math.asin(Math.sqrt(x)); }
  function say(t) { AMSG.textContent = t; AMSG.hidden = !t; }
  function tel(p) { return String(p || '').replace(/[^0-9+]/g, ''); }
  // clinic row: [id, name, city, address, postal, lat, lng, phone, web, mode, virtual, youth, how, hours{}, notes, wheelchair, langs[]]
  function obj(r) { return {id: r[0], n: r[1], c: r[2], a: r[3], p: r[4], lat: r[5], lng: r[6], ph: r[7], w: r[8], m: r[9], v: r[10], y: r[11],
    how: r[12], h: r[13] || {}, hn: r[14], wc: r[15], l: r[16] || []}; }
  // ER row: [label, city, address, lat, lng, phone, web, 24h, hours{}, notes, kids, authority]
  function eobj(r) { return {n: r[0], c: r[1], a: r[2], lat: r[3], lng: r[4], ph: r[5], w: r[6], h24: r[7], h: r[8] || {}, hn: r[9], k: r[10], org: r[11]}; }

  // ---- time in Vancouver ----
  function nowBC() {
    try {
      var p = new Intl.DateTimeFormat('en-CA', {timeZone: 'America/Vancouver', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'}).formatToParts(new Date());
      var o = {}; p.forEach(function (x) { o[x.type] = x.value; });
      return {d: DAYS.indexOf(o.weekday.slice(0, 3)), t: o.hour + ':' + o.minute};
    } catch (e) { var d = new Date(); return {d: (d.getDay() + 6) % 7, t: ('0' + d.getHours()).slice(-2) + ':' + ('0' + d.getMinutes()).slice(-2)}; }
  }
  var NOW = nowBC();
  function openAt(h, day, t) {
    var today = h[DAYS[day]] || [], prev = h[DAYS[(day + 6) % 7]] || [];
    for (var i = 0; i < today.length; i++) { var a = today[i][0], b = today[i][1];
      if (b > a ? (t >= a && t < b) : t >= a) return true; }
    for (var j = 0; j < prev.length; j++) { var pa = prev[j][0], pb = prev[j][1]; if (pb <= pa && t < pb) return true; }
    return false;
  }
  function hasHours(s) { return Object.keys(s.h).length > 0; }
  function isOpen(s) { return hasHours(s) && openAt(s.h, NOW.d, NOW.t); }
  function wknd(s) { return !!(s.h.Sat || s.h.Sun); }
  function eve(s) { return Object.keys(s.h).some(function (d) { return s.h[d].some(function (r) { return r[1] >= '18:00' || r[1] <= r[0]; }); }); }
  function t12(x) { var p = x.split(':'), h = +p[0], m = p[1]; if ((h === 0 || h === 24) && m === '00') return 'midnight';
    var s = h < 12 ? 'AM' : 'PM'; h = h % 12 || 12; return h + (m === '00' ? '' : ':' + m) + ' ' + s; }
  function rng(r) { return r.map(function (x) { return t12(x[0]) + ' to ' + t12(x[1]); }).join(', '); }
  function todayLine(s) {
    if (!hasHours(s)) return '';
    var r = s.h[DAYS[NOW.d]];
    var st = isOpen(s) ? '<span class="dr-open">Open now</span>' : '<span class="dr-closed">Closed now</span>';
    return '<p class="dr-today">' + st + ' · Today: ' + (r ? rng(r) : 'closed') + '</p>';
  }
  function weekTable(s) {
    if (!hasHours(s)) return s.hn ? '<p class="cc-ages">' + esc(s.hn) + '</p>' : '';
    return '<details class="dr-hrs"><summary>Usual hours</summary><table>' + DAYS.map(function (d) {
      return '<tr' + (d === DAYS[NOW.d] ? ' class="dr-tod"' : '') + '><th>' + DL[d] + '</th><td>' + (s.h[d] ? rng(s.h[d]) : 'Closed') + '</td></tr>'; }).join('') +
      '</table>' + (s.hn ? '<p>' + esc(s.hn) + '</p>' : '') + '</details>';
  }

  function current() {
    var city = CITY.value, q = (Q.value || '').trim().toLowerCase(), lang = LANG.value;
    var out = ROWS.filter(function (s) {
      if (city && !me && s.c !== city) return false;
      if (q && s.n.toLowerCase().indexOf(q) < 0 && s.c.toLowerCase().indexOf(q) < 0 && s.a.toLowerCase().indexOf(q) < 0) return false;
      if ((filt.walk || filt.appt) && !((filt.walk && s.m === 'walk') || (filt.appt && s.m === 'appt'))) return false;
      if (filt.virt && !(s.v || s.m === 'phone')) return false;
      if (filt.open && !isOpen(s)) return false;
      if (filt.wknd && !wknd(s)) return false;
      if (filt.eve && !eve(s)) return false;
      if (filt.wc && !s.wc) return false;
      if (lang && s.l.indexOf(lang) < 0) return false;
      return true;
    });
    if (me) { out.forEach(function (s) { s._d = km(me, s); }); out = out.filter(function (s) { return s._d < 30; }); out.sort(function (a, b) { return a._d - b._d; }); }
    else { var cnt = {}; ROWS.forEach(function (s) { cnt[s.c] = (cnt[s.c] || 0) + 1; });
      out.sort(function (a, b) { return (isOpen(b) - isOpen(a)) || (cnt[b.c] - cnt[a.c]) || a.c.localeCompare(b.c) || a.n.localeCompare(b.n); }); }
    return out;
  }
  function card(s) {
    var tags = '<span class="cc-b dr-b-' + s.m + '">' + MODE[s.m] + '</span>' + (s.v && s.m !== 'phone' ? '<span class="cc-b">Phone or video too</span>' : '') +
      (s.y ? '<span class="cc-b">Youth</span>' : '') + (wknd(s) ? '<span class="cc-b cc-b-t">Weekends</span>' : '') + (s.wc ? '<span class="cc-b cc-b-t">Wheelchair access</span>' : '');
    var dist = s._d != null ? '<span class="cc-dist">' + (s._d < 1 ? Math.round(s._d * 1000) + ' m' : s._d.toFixed(1) + ' km') + '</span>' : '';
    var links = [];
    if (s.ph) links.push('<a href="tel:' + esc(tel(s.ph)) + '">Call ' + esc(s.ph) + '</a>');
    if (s.w) links.push('<a href="' + esc(s.w) + '" rel="noopener nofollow" target="_blank">Website</a>');
    links.push('<a href="https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(s.a + ', ' + s.c + ', BC') + '" rel="noopener" target="_blank">Directions</a>');
    return '<li class="cc-card"><div class="cc-top"><h3>' + esc(s.n) + '</h3>' + dist + '</div><p class="cc-tags">' + tags + '</p>' +
      '<p class="cc-where">' + esc(s.a) + ', ' + esc(s.c) + '</p>' + todayLine(s) + '<p class="cc-ages">' + esc(s.how) + '</p>' +
      (s.l.length ? '<p class="cc-ages">Also speaks: ' + esc(s.l.join(', ')) + '</p>' : '') + weekTable(s) +
      '<p class="cc-links">' + links.join('') + '</p></li>';
  }
  function erLine(e, d) {
    var ds = DAYS.filter(function (x) { return e.h[x]; }), same = ds.length === 7 && ds.every(function (x) { return rng(e.h[x]) === rng(e.h.Mon); });
    var hrs = e.h24 ? 'Open 24 hours' : (ds.length ? (openAt(e.h, NOW.d, NOW.t) ? 'Open now' : 'Closed now') + ' · ' + (same ? 'Every day, ' + rng(e.h.Mon) : ds.map(function (x) { return x + ' ' + rng(e.h[x]); }).join('; ')) : 'Call ahead for hours');
    return '<li><strong>' + esc(e.n) + '</strong>' + (e.k ? ' <span class="cc-b dr-b-kids">Children</span>' : '') + (d != null ? ' <span class="cc-dist">' + d.toFixed(0) + ' km</span>' : '') +
      '<br><span class="cc-where">' + esc(e.a) + ', ' + esc(e.c) + (e.ph ? ' · <a href="tel:' + esc(tel(e.ph)) + '">' + esc(e.ph) + '</a>' : '') + '</span>' +
      '<br><span class="cc-ages"><b>' + esc(hrs) + '</b>' + (!e.h24 && e.hn ? ' · ' + esc(e.hn) : '') + '</span></li>';
  }
  function nearErs() {
    var c = me;
    if (!c && CITY.value) { var l = ROWS.filter(function (s) { return s.c === CITY.value; }); if (l.length) c = {lat: l.reduce(function (a, s) { return a + s.lat; }, 0) / l.length, lng: l.reduce(function (a, s) { return a + s.lng; }, 0) / l.length}; }
    if (!c) { ERN.hidden = true; return; }
    var e = ERS.map(function (x) { return [km(c, x), x]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, 3);
    ERN.innerHTML = '<h3>Nearest emergency departments</h3><p class="cc-agenote">For anything life-threatening, call 9-1-1.</p><ul class="cc-plain">' + e.map(function (x) { return erLine(x[1], x[0]); }).join('') + '</ul>';
    ERN.hidden = false;
  }
  function render() {
    if (!D) return;
    var out = current();
    COUNT.innerHTML = '<b>' + out.length + '</b> ' + (out.length === 1 ? 'clinic' : 'clinics') +
      (me ? ' within 30 km, closest first' : CITY.value ? ' in ' + esc(CITY.value) : ' in B.C.') + (filt.open ? ' open now by their usual hours' : '');
    LIST.innerHTML = out.slice(0, shown).map(card).join('') || '<li class="cc-none">No clinic matches. Try fewer filters or another city, or see <a href="https://www.healthlinkbc.ca/health-services/urgent-and-primary-care-centres" rel="noopener" target="_blank">urgent and primary care centres</a> on HealthLink BC.</li>';
    MORE.hidden = out.length <= shown;
    nearErs();
    if (map) plot(out);
  }
  function plot(list) {
    if (!layer) return; layer.clearLayers(); var pts = [];
    if (ER.checked) ERS.forEach(function (e) {
      var m = L.marker([e.lat, e.lng], {icon: L.divIcon({className: 'dr-ericon', html: '<span>+</span>', iconSize: [20, 20]}), title: e.n, zIndexOffset: -100});
      m.bindPopup('<strong>' + esc(e.n) + '</strong><br>' + esc(e.a) + '<br>' + (e.h24 ? 'Open 24 hours' : 'Limited hours, call ahead') + (e.ph ? '<br><a href="tel:' + esc(tel(e.ph)) + '">' + esc(e.ph) + '</a>' : ''));
      m.addTo(layer);
    });
    list.forEach(function (s) {
      var col = s.m === 'walk' ? '#3F6B2A' : '#4C6474';
      var m = L.circleMarker([s.lat, s.lng], {radius: 7, weight: 1, color: '#fff', fillOpacity: .92, fillColor: col});
      m.bindPopup('<strong>' + esc(s.n) + '</strong><br>' + esc(s.a) + '<br>' + MODE[s.m] + (s.ph ? '<br><a href="tel:' + esc(tel(s.ph)) + '">' + esc(s.ph) + '</a>' : ''));
      m.addTo(layer); pts.push([s.lat, s.lng]);
    });
    if (me) { L.circleMarker([me.lat, me.lng], {radius: 8, color: '#141414', fillColor: '#EEF5C2', fillOpacity: 1}).addTo(layer); pts.push([me.lat, me.lng]); }
    if (pts.length) map.fitBounds(pts, {maxZoom: 14, padding: [20, 20]});
  }
  function withLeaflet(fn) {
    if (window.L && L.map) { fn(); return; }
    if (lfWait) { lfWait.push(fn); return; } lfWait = [fn];
    var sc = document.createElement('script'); sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    sc.onload = function () { var w = lfWait; lfWait = null; w.forEach(function (f) { f(); }); };
    sc.onerror = function () { lfWait = null; $('drMap').innerHTML = '<p class="sr-count">The map couldn\'t load. The list below still works.</p>'; };
    document.head.appendChild(sc);
  }
  function loadMap() {
    if (map) return;
    withLeaflet(function () {
      var box = $('drMap'); box.innerHTML = '';
      map = L.map(box, {scrollWheelZoom: false}).setView([49.2, -122.95], 9);
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'}).addTo(map);
      layer = L.layerGroup().addTo(map);
      [100, 600, 1500].forEach(function (ms) { setTimeout(function () { map.invalidateSize(); }, ms); });
      if (D) plot(current());
    });
  }
  function load(cb) {
    if (D) { if (cb) cb(); return; }
    if (cb) { (load.q = load.q || []).push(cb); }
    if (loading) return; loading = true;
    fetch(window.DR_DATA).then(function (r) { return r.json(); }).then(function (d) {
      D = d; ROWS = d.c.map(obj); ERS = d.e.map(eobj);
      try { var p = new URLSearchParams(location.search); if (p.get('city')) CITY.value = p.get('city'); if (p.get('q')) Q.value = p.get('q'); } catch (e) {}
      render(); loadMap(); (load.q || []).forEach(function (f) { f(); }); load.q = [];
    }).catch(function () { loading = false; say('The list couldn\'t load. Please refresh the page.'); });
  }
  function geocode(v) {
    say('Finding that address...');
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(v))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || !f.geometry || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') { say('We couldn\'t find that address in B.C. Try adding the city, for example "123 Main St, Burnaby".'); return; }
        load(function () { say('Showing clinics within 30 km of ' + f.properties.fullAddress.replace(/, BC$/, '') + '.'); me = {lat: f.geometry.coordinates[1], lng: f.geometry.coordinates[0]}; shown = 20; render(); });
      }).catch(function () { say('Address search isn\'t working right now. Try "Use my location", or pick your city.'); });
  }
  $('drAForm').addEventListener('submit', function (e) {
    e.preventDefault(); var v = $('drA').value.trim();
    if (!v) { say('Type an address, for example "2550 W 10th Ave, Vancouver".'); return; }
    $('drA').blur(); geocode(v);
  });
  $('drNear').onclick = function () {
    var b = this; if (!navigator.geolocation) { say('Your browser can\'t share your location. Type your address instead.'); return; }
    b.textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (pos) {
      b.textContent = 'Use my location';
      load(function () { say('Showing clinics within 30 km of you.'); me = {lat: pos.coords.latitude, lng: pos.coords.longitude}; shown = 20; render(); });
    }, function () { b.textContent = 'Use my location'; say('Location is blocked in your browser. Type your address instead.'); }, {timeout: 10000, maximumAge: 600000});
  };
  CITY.onchange = function () { me = null; say(''); shown = 20; load(render); };
  LANG.onchange = function () { shown = 20; load(render); };
  ER.onchange = function () { if (map && D) plot(current()); };
  var t; Q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { shown = 20; load(render); }, 150); });
  TOOL.querySelectorAll('.sr-chip[data-f]').forEach(function (b) {
    b.onclick = function () { var f = b.dataset.f; filt[f] = !filt[f]; b.setAttribute('aria-pressed', !!filt[f]); NOW = nowBC(); shown = 20; load(render); };
  });
  MORE.onclick = function () { shown += 20; render(); };
  $('drMap').addEventListener('click', function () { load(); });
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); load(); } }, {rootMargin: '200px'});
    io.observe(TOOL);
  } else load();
})();
