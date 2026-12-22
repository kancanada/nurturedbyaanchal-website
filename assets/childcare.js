/* B.C. childcare finder (Claude, Dec 22, 2026). Data: /data/childcare-finder.json, made from B.C.'s open data by
   _tools/childcare.py. Address search uses the B.C. Address Geocoder, like the schools finder. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var TOOL = $('tool'); if (!TOOL) return;
  var LIST = $('ccList'), MORE = $('ccMore'), COUNT = $('ccCount'), CITY = $('ccCity'), Q = $('ccQ'), TENX = $('ccTenX'), AMSG = $('ccAMsg');
  var D = null, ROWS = [], me = null, meCity = '', shown = 20, map = null, layer = null, loading = false, lfWait = null;
  var filt = {}, ages = {};
  var AGE = {u3: 'Under 3', '35': '3 to 5', pre: 'Preschool', sa: 'Before and after school', mx: 'Mixed ages'};
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function km(a, b) { var R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dn = (b.lng - a.lng) * r;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dn / 2) * Math.sin(dn / 2); return 2 * R * Math.asin(Math.sqrt(x)); }
  function say(t) { AMSG.textContent = t; AMSG.hidden = !t; }
  // row: [id, name, type G/F, city, address, postal, lat, lng, phone, fee 1/0, ten 1/0, ages, region index, website, spaces]
  function obj(r) { return {id: r[0], n: r[1], t: r[2], c: r[3], a: r[4], p: r[5], lat: r[6], lng: r[7], ph: r[8], f: r[9], ten: r[10],
    ag: r[11] ? r[11].split(' ') : [], ri: r[12], w: r[13], sp: r[14]}; }

  function current() {
    var city = CITY.value, q = (Q.value || '').trim().toLowerCase(), anyAge = Object.keys(ages).some(function (k) { return ages[k]; });
    var out = ROWS.filter(function (s) {
      if (city && !me && s.c !== city) return false;
      if (q && s.n.toLowerCase().indexOf(q) < 0 && s.c.toLowerCase().indexOf(q) < 0) return false;
      if (filt.ten && !s.ten) return false;
      if (filt.fee && !s.f) return false;
      if ((filt.G || filt.F) && !filt[s.t]) return false;
      if (anyAge && !s.ag.some(function (a) { return ages[a]; })) return false;
      return true;
    });
    if (me) { out.forEach(function (s) { s._d = km(me, s); }); out = out.filter(function (s) { return s._d < 25; }); out.sort(function (a, b) { return a._d - b._d; }); }
    else out.sort(function (a, b) { return b.ten - a.ten || a.n.replace(/^[^A-Za-z0-9]+/, '').localeCompare(b.n.replace(/^[^A-Za-z0-9]+/, '')); });
    return out;
  }
  function card(s) {
    var b = (s.ten ? '<span class="cc-b cc-b-ten">$10 a Day</span>' : '') + (s.f ? '<span class="cc-b">Fee reduction</span>' : '') +
      '<span class="cc-b cc-b-t">' + (s.t === 'F' ? 'In a home' : 'Centre') + '</span>';
    var where = s.a ? esc(s.a) + ', ' + esc(s.c) : 'Near ' + esc(s.p) + ', ' + esc(s.c);
    var dist = s._d != null ? '<span class="cc-dist">' + (s._d < 1 ? Math.round(s._d * 1000) + ' m' : s._d.toFixed(1) + ' km') + (s.t === 'F' ? ' (about)' : '') + '</span>' : '';
    var links = [];
    if (s.ph) links.push('<a href="tel:' + esc(s.ph.replace(/[^0-9+]/g, '')) + '">Call ' + esc(s.ph) + '</a>');
    if (s.w) links.push('<a href="' + esc(s.w) + '" rel="noopener nofollow" target="_blank">Website</a>');
    if (s.a) links.push('<a href="https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(s.a + ', ' + s.c + ', BC') + '" rel="noopener" target="_blank">Directions</a>');
    if (s.ri >= 0 && D.r[s.ri]) links.push('<a href="' + esc(D.r[s.ri]) + '" rel="noopener nofollow" target="_blank" title="Opens the health authority\'s inspection site. Search the centre\'s name there.">Inspection reports</a>');
    return '<li class="cc-card"><div class="cc-top"><h3>' + esc(s.n) + '</h3>' + dist + '</div><p class="cc-tags">' + b + '</p>' +
      '<p class="cc-where">' + where + '</p>' +
      (s.ag.length ? '<p class="cc-ages">Ages: ' + s.ag.map(function (a) { return AGE[a] || a; }).join(', ') + '</p>' : '') +
      (s.sp ? '<p class="cc-ages">Licensed spaces: ' + esc(s.sp) + '</p>' : '') +
      '<p class="cc-links">' + links.join('') + '</p></li>';
  }
  function tenExtra() {
    if (!filt.ten || !D) { TENX.hidden = true; return; }
    var city = CITY.value || (me ? meCity : ''), q = (Q.value || '').trim().toLowerCase();
    if (me && !city) { TENX.innerHTML = '<p>Most $10 a Day centres aren\'t on the map. <a href="/childcare/10-a-day-centres/">See every $10 a Day centre by city</a>.</p>'; TENX.hidden = false; return; }
    var x = D.x.filter(function (t) { return (!city || t[1] === city) && (!q || t[0].toLowerCase().indexOf(q) >= 0 || t[1].toLowerCase().indexOf(q) >= 0); });
    if (!x.length) { TENX.hidden = true; return; }
    TENX.innerHTML = '<h3>' + x.length + ' more $10 a Day centre' + (x.length === 1 ? '' : 's') + (city ? ' in ' + esc(city) : '') + '</h3>' +
      '<p>These are on the province\'s $10 a Day list but not in its map data, so we don\'t have their address. Search the name to find them.</p><ul class="cc-ten">' +
      x.slice(0, 200).map(function (t) { return '<li><strong>' + esc(t[0]) + '</strong> · ' + esc(t[1]) + '<br><span class="cc-where">' + esc(t[3]) + (t[2] ? ' · ' + esc(t[2]) : '') + '</span></li>'; }).join('') + '</ul>';
    TENX.hidden = false;
  }
  function render() {
    if (!D) return;
    var out = current();
    COUNT.innerHTML = '<b>' + out.length.toLocaleString() + '</b> ' + (out.length === 1 ? 'listing' : 'listings') +
      (me ? ' within 25 km, closest first' : CITY.value ? ' in ' + esc(CITY.value) : ' in B.C.');
    LIST.innerHTML = out.slice(0, shown).map(card).join('') || '<li class="cc-none">Nothing matches. Try fewer filters, or another city.</li>';
    MORE.hidden = out.length <= shown;
    tenExtra();
    if (map) plot(out);
  }
  function plot(list) {
    if (!layer) return; layer.clearLayers(); var pts = [];
    list.slice(0, 700).forEach(function (s) {
      var col = s.ten ? '#C2410C' : s.t === 'F' ? '#8A8A5C' : '#4C6474';
      var m = L.circleMarker([s.lat, s.lng], {radius: s.ten ? 8 : 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: col});
      m.bindPopup('<strong>' + esc(s.n) + '</strong><br>' + (s.a ? esc(s.a) : 'Home daycare near ' + esc(s.p)) + (s.ph ? '<br><a href="tel:' + esc(s.ph.replace(/[^0-9+]/g, '')) + '">' + esc(s.ph) + '</a>' : ''));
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
    sc.onerror = function () { lfWait = null; $('ccMap').innerHTML = '<p class="sr-count">The map couldn\'t load. The list below still works.</p>'; };
    document.head.appendChild(sc);
  }
  function loadMap() {
    if (map) return;
    withLeaflet(function () {
      var box = $('ccMap'); box.innerHTML = '';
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
    fetch(window.CC_DATA).then(function (r) { return r.json(); }).then(function (d) {
      D = d; ROWS = d.c.map(obj);
      try { var p = new URLSearchParams(location.search); if (p.get('city')) CITY.value = p.get('city'); if (p.get('q')) Q.value = p.get('q');
        if (p.get('ten') === '1') { filt.ten = true; var b = TOOL.querySelector('[data-f=ten]'); if (b) b.setAttribute('aria-pressed', 'true'); } } catch (e) {}
      render(); loadMap(); (load.q || []).forEach(function (f) { f(); }); load.q = [];
    }).catch(function () { loading = false; say('The list couldn\'t load. Please refresh the page.'); });
  }
  function geocode(v) {
    say('Finding that address...');
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(v))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || !f.geometry || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') { say('We couldn\'t find that address in B.C. Try adding the city, for example "123 Main St, Burnaby".'); return; }
        load(function () { say('Showing child care within 25 km of ' + f.properties.fullAddress.replace(/, BC$/, '') + '.'); me = {lat: f.geometry.coordinates[1], lng: f.geometry.coordinates[0]}; meCity = f.properties.localityName || ''; shown = 20; render(); });
      }).catch(function () { say('Address search isn\'t working right now. Try "Use my location", or pick your city.'); });
  }
  $('ccAForm').addEventListener('submit', function (e) {
    e.preventDefault(); var v = $('ccA').value.trim();
    if (!v) { say('Type an address, for example "2550 W 10th Ave, Vancouver".'); return; }
    $('ccA').blur(); geocode(v);
  });
  $('ccNear').onclick = function () {
    var b = this; if (!navigator.geolocation) { say('Your browser can\'t share your location. Type your address instead.'); return; }
    b.textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (pos) {
      b.textContent = 'Use my location';
      load(function () { say('Showing child care within 25 km of you.'); me = {lat: pos.coords.latitude, lng: pos.coords.longitude}; meCity = ''; shown = 20; render(); });
    }, function () { b.textContent = 'Use my location'; say('Location is blocked in your browser. Type your address instead.'); }, {timeout: 10000, maximumAge: 600000});
  };
  CITY.onchange = function () { me = null; meCity = ''; say(''); shown = 20; load(render); };
  var t; Q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { shown = 20; load(render); }, 150); });
  TOOL.querySelectorAll('.sr-chip[data-f]').forEach(function (b) {
    b.onclick = function () { var f = b.dataset.f; filt[f] = !filt[f]; b.setAttribute('aria-pressed', !!filt[f]); shown = 20; load(render); };
  });
  TOOL.querySelectorAll('.sr-chip[data-age]').forEach(function (b) {
    b.onclick = function () { var a = b.dataset.age; ages[a] = !ages[a]; b.setAttribute('aria-pressed', !!ages[a]); shown = 20; load(render); };
  });
  MORE.onclick = function () { shown += 20; render(); };
  $('ccMap').addEventListener('click', function () { load(); });
  // load when the finder comes into view (city pages and the hub both start with a city or all of B.C.)
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); load(); } }, {rootMargin: '200px'});
    io.observe(TOOL);
  } else load();
})();
