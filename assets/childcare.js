/* B.C. daycare finder (Claude, Dec 22, 2026). Data: /data/childcare-finder.json, made from B.C.'s open data by
   _tools/childcare.py. Address search uses the B.C. Address Geocoder, like the schools finder.
   Layout follows the schools hub: address first, one answer panel with the closest daycares, and the map,
   filters and full list folded behind "See all daycares and filters". */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var TOOL = $('tool'); if (!TOOL) return;
  var LIST = $('ccList'), MORE = $('ccMore'), COUNT = $('ccCount'), CITY = $('ccCity'), Q = $('ccQ'), TENX = $('ccTenX'), AMSG = $('ccAMsg');
  var ALL = $('ccAll'), ALLBTN = $('ccAllBtn'), ANS = $('ccAns'), ALLTXT = TOOL.dataset.allbtn || 'See all daycares and filters';
  var D = null, ROWS = [], me = null, meCity = '', meLabel = '', shown = 20, map = null, layer = null, loading = false, lfWait = null, picks = [], miniMap = null;
  var R_ALL = 10; // km: the full list and map around an address
  var filt = {}, ages = {};
  var AGE = {u3: 'Under 3', '35': '3 to 5', pre: 'Preschool', sa: 'Before and after school', mx: 'Mixed ages'};
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  function slug(t) { return t.toLowerCase().replace(/[’'.]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, ''); }
  function km(a, b) { var R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dn = (b.lng - a.lng) * r;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dn / 2) * Math.sin(dn / 2); return 2 * R * Math.asin(Math.sqrt(x)); }
  function dist(s) { var d = s._d; if (s.t === 'F') return 'about ' + Math.max(1, Math.round(d)) + ' km'; return d < 1 ? Math.max(50, Math.round(d * 1000 / 50) * 50) + ' m' : d.toFixed(1) + ' km'; }
  function tel(s) { return s.ph ? '<a href="tel:' + esc(s.ph.replace(/[^0-9+]/g, '')) + '">' + esc(s.ph) + '</a>' : ''; }
  function insp(s, label) { return s.ri >= 0 && D.r[s.ri] ? '<a href="' + esc(D.r[s.ri]) + '" rel="noopener nofollow" target="_blank" title="Opens the health authority\'s inspection site. Search the daycare\'s name there.">' + (label || 'Inspection reports') + '</a>' : ''; }
  function say(t) { AMSG.textContent = t; AMSG.hidden = !t; }
  // row: [id, name, type G/F, city, address, postal, lat, lng, phone, fee 1/0, ten 1/0, ages, region index, website, spaces]
  function obj(r) { return {id: r[0], n: r[1], t: r[2], c: r[3], a: r[4], p: r[5], lat: r[6], lng: r[7], ph: r[8], f: r[9], ten: r[10],
    ag: r[11] ? r[11].split(' ') : [], ri: r[12], w: r[13], sp: r[14]}; }

  // ---------- the full list (behind "See all daycares and filters") ----------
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
    if (me) { out = out.filter(function (s) { return s._d < R_ALL; }); out.sort(function (a, b) { return a._d - b._d; }); }
    else out.sort(function (a, b) { return b.ten - a.ten || a.n.replace(/^[^A-Za-z0-9]+/, '').localeCompare(b.n.replace(/^[^A-Za-z0-9]+/, '')); });
    return out;
  }
  function card(s) {
    var b = (s.ten ? '<span class="cc-b cc-b-ten">$10 a Day</span>' : '') + (s.f ? '<span class="cc-b">Fee reduction</span>' : '') +
      '<span class="cc-b cc-b-t">' + (s.t === 'F' ? 'In a home' : 'Centre') + '</span>';
    var where = s.a ? esc(s.a) + ', ' + esc(s.c) : 'Near ' + esc(s.p) + ', ' + esc(s.c);
    var dd = me && s._d != null ? '<span class="cc-dist">' + dist(s) + '</span>' : '';
    var links = [];
    if (s.ph) links.push('<a href="tel:' + esc(s.ph.replace(/[^0-9+]/g, '')) + '">Call ' + esc(s.ph) + '</a>');
    if (s.w) links.push('<a href="' + esc(s.w) + '" rel="noopener nofollow" target="_blank">Website</a>');
    if (s.a) links.push('<a href="https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(s.a + ', ' + s.c + ', BC') + '" rel="noopener" target="_blank">Directions</a>');
    if (insp(s)) links.push(insp(s));
    return '<li class="cc-card"><div class="cc-top"><h3>' + esc(s.n) + '</h3>' + dd + '</div><p class="cc-tags">' + b + '</p>' +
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
    if (!D || ALL.hidden) return;
    var out = current();
    COUNT.innerHTML = '<b>' + out.length.toLocaleString() + '</b> ' + (out.length === 1 ? 'listing' : 'listings') +
      (me ? ' within ' + R_ALL + ' km of ' + esc(meLabel || 'you') + ', closest first' : CITY.value ? ' in ' + esc(CITY.value) : ' in B.C.');
    LIST.innerHTML = out.slice(0, shown).map(card).join('') || '<li class="cc-none">Nothing matches. Try fewer filters, or another city.</li>';
    MORE.hidden = out.length <= shown;
    tenExtra();
    if (map) plot(out);
  }
  function colour(s) { return s.ten ? '#C2410C' : s.t === 'F' ? '#8A8A5C' : '#4C6474'; }
  function plot(list) {
    if (!layer) return; layer.clearLayers(); var pts = [];
    list.slice(0, 700).forEach(function (s, i) {
      var m = L.circleMarker([s.lat, s.lng], {radius: s.ten ? 8 : 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: colour(s)});
      m.bindPopup('<strong>' + esc(s.n) + '</strong><br>' + (s.a ? esc(s.a) : 'Home daycare near ' + esc(s.p)) + (s.ph ? '<br>' + tel(s) : ''));
      m.addTo(layer); if (!me || i < 30) pts.push([s.lat, s.lng]);
    });
    if (me) { L.circleMarker([me.lat, me.lng], {radius: 8, color: '#141414', fillColor: '#EEF5C2', fillOpacity: 1}).addTo(layer); pts.push([me.lat, me.lng]); }
    if (pts.length) map.fitBounds(pts, {maxZoom: me ? 15 : 14, padding: [20, 20]});
  }
  function withLeaflet(fn) {
    if (window.L && L.map) { fn(); return; }
    if (lfWait) { lfWait.push(fn); return; } lfWait = [fn];
    var sc = document.createElement('script'); sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    sc.onload = function () { var w = lfWait; lfWait = null; w.forEach(function (f) { f(); }); };
    sc.onerror = function () { lfWait = null; $('ccMap').innerHTML = '<p class="sr-count">The map couldn\'t load. The list below still works.</p>'; };
    document.head.appendChild(sc);
  }
  function tiles(m) { L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'}).addTo(m); }
  function loadMap() {
    if (map) { setTimeout(function () { map.invalidateSize(); if (D) plot(current()); }, 50); return; }
    withLeaflet(function () {
      var box = $('ccMap'); box.innerHTML = '';
      map = L.map(box, {scrollWheelZoom: false}).setView([49.2, -122.95], 9); tiles(map);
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
      var q = load.q || []; load.q = []; q.forEach(function (f) { f(); });
    }).catch(function () { loading = false; say('The list couldn\'t load. Please refresh the page.'); });
  }
  function showAll(scroll) {
    if (ALL.hidden) { ALL.hidden = false; ALLBTN.setAttribute('aria-expanded', 'true'); ALLBTN.textContent = 'Hide the full list'; }
    load(function () { render(); loadMap(); });
    if (scroll) setTimeout(function () { ALL.scrollIntoView({behavior: 'smooth', block: 'start'}); }, 60);
  }
  ALLBTN.onclick = function () {
    if (ALL.hidden) showAll(false);
    else { ALL.hidden = true; ALLBTN.setAttribute('aria-expanded', 'false'); ALLBTN.textContent = ALLTXT; }
  };
  $('ccByName').onclick = function (e) { e.preventDefault(); showAll(true); setTimeout(function () { Q.focus(); }, 300); };

  // ---------- the answer panel after an address ----------
  function nearest() {
    ROWS.forEach(function (s) { s._d = km(me, s); });
    var by = ROWS.slice().sort(function (a, b) { return a._d - b._d; });
    function pick(r) {
      var ten = by.filter(function (s) { return s.ten && s._d <= r; }).slice(0, 3);
      var g = by.filter(function (s) { return !s.ten && s.t === 'G' && s._d <= r; });
      var f = by.filter(function (s) { return !s.ten && s.t === 'F' && s._d <= r; });
      var nf = Math.min(2, f.length), ng = Math.min(8 - ten.length - nf, g.length);
      nf = Math.min(8 - ten.length - ng, f.length);
      return {ten: ten, g: g.slice(0, ng), f: f.slice(0, nf), r: r};
    }
    var o = pick(5); if (o.ten.length + o.g.length + o.f.length < 3) o = pick(25);
    return o;
  }
  function row(s) {
    var bits = [s.t === 'F' ? 'In a home' : 'Centre', dist(s)];
    if (s.ag.length) bits.push('Ages: ' + s.ag.map(function (a) { return AGE[a] || a; }).join(', '));
    if (s.ph) bits.push(tel(s));
    if (insp(s)) bits.push(insp(s, 'Inspections'));
    return '<li><strong>' + esc(s.n) + '</strong>' + (s.ten ? '<span class="cc-b cc-b-ten">$10 a Day</span>' : '') + (s.f ? '<span class="cc-b">Fee reduction</span>' : '') +
      '<span class="sr-why">' + bits.join(' · ') + '</span></li>';
  }
  function answer() {
    var o = nearest(), h = '<h2 class="sr-ans-h">Daycares near ' + esc(meLabel || 'you') + '</h2><div class="sr-ans-grid"><div>';
    picks = o.ten.concat(o.g, o.f);
    if (o.r > 5 && picks.length) h += '<p class="sr-sub">Fewer than 3 daycares within 5 km, so these are within ' + o.r + ' km.</p>';
    if (!picks.length) h += '<p class="sr-sub">We found no licensed daycare within 25 km in B.C.\'s data. Try a nearby town, or <button type="button" class="sr-link" data-all>see every daycare</button>.</p>';
    if (o.ten.length) h += '<h3>$10 a Day near you</h3><ol class="sr-picks cc-picks">' + o.ten.map(row).join('') + '</ol>';
    if (o.g.length) h += '<h3>' + (o.ten.length ? 'Other daycare centres' : 'Daycare centres near you') + '</h3><ol class="sr-picks cc-picks">' + o.g.map(row).join('') + '</ol>';
    if (o.f.length) h += '<h3>Home daycares nearby</h3><p class="sr-sub">Licensed care in the provider\'s own home. We show the area, not the street, so distances are rough.</p><ol class="sr-picks cc-picks">' + o.f.map(row).join('') + '</ol>';
    var city = meCity, xn = city ? D.x.filter(function (t) { return t[1] === city; }).length : 0;
    if (xn) h += '<p class="cc-tenmore">The province lists ' + xn + ' more $10 a Day centre' + (xn === 1 ? '' : 's') + ' in ' + esc(city) + ' without an address, so ' + (xn === 1 ? 'it isn\'t' : 'they aren\'t') +
      ' on the map. <a href="/childcare/10-a-day-centres/#c-' + slug(city) + '">See ' + (xn === 1 ? 'it' : 'them') + '</a>.</p>';
    h += '<div class="sr-getin"><h3>How to get a spot</h3><ul>' +
      '<li>Each daycare keeps its own waitlist. There\'s no central list, even for <a href="' + esc(window.CC_TENFAQ) + '" rel="noopener" target="_blank">$10 a Day centres</a>, so contact each one.</li>' +
      '<li>Most parents join several waitlists at once, near home and near work.</li>' +
      '<li>When you call, ask about open spaces, the ages they take and the monthly fee after fee reduction. We don\'t know these, and they change often.</li>' +
      '<li>Household income up to $111,000? You can also apply for the <a href="' + esc(window.CC_ACCB) + '" rel="noopener" target="_blank">Affordable Child Care Benefit</a>.</li>' +
      '</ul></div>';
    h += '<p class="sr-ans-go"><button type="button" class="btn" data-all>See all daycares on a map</button></p></div>';
    h += '<div class="sr-mini" id="ccMini" aria-hidden="true"></div></div>';
    ANS.innerHTML = h; ANS.hidden = false; mini();
    ANS.scrollIntoView({behavior: 'smooth', block: 'start'});
  }
  ANS.addEventListener('click', function (e) { if (e.target.closest('[data-all]')) { e.preventDefault(); CITY.value = ''; showAll(true); } });
  function mini() {
    var box = $('ccMini'); if (!box || !matchMedia('(min-width:900px)').matches) return;
    withLeaflet(function () {
      if (miniMap) { miniMap.remove(); miniMap = null; }
      miniMap = L.map(box, {scrollWheelZoom: false, zoomControl: false}); tiles(miniMap);
      var pts = [[me.lat, me.lng]];
      L.circleMarker([me.lat, me.lng], {radius: 7, color: '#141414', fillColor: '#EEF5C2', fillOpacity: 1}).bindTooltip('You').addTo(miniMap);
      picks.forEach(function (s) { L.circleMarker([s.lat, s.lng], {radius: s.ten ? 8 : 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: colour(s)}).bindTooltip(s.n).addTo(miniMap); pts.push([s.lat, s.lng]); });
      miniMap.fitBounds(pts, {padding: [24, 24], maxZoom: 15});
    });
  }
  function setMe(lat, lng, label, city) {
    load(function () {
      say(''); me = {lat: lat, lng: lng}; meLabel = label; meCity = city || ''; shown = 20;
      answer(); render();
    });
  }
  function geocode(v) {
    say('Finding that address...'); load();
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(v))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || !f.geometry || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') { say('We couldn\'t find that address in B.C. Try adding the city, for example "123 Main St, Burnaby".'); return; }
        setMe(f.geometry.coordinates[1], f.geometry.coordinates[0], f.properties.fullAddress.replace(/, BC$/, ''), f.properties.localityName || '');
      }).catch(function () { say('Address search isn\'t working right now. Try "Use my location", or pick a city below.'); });
  }
  $('ccAForm').addEventListener('submit', function (e) {
    e.preventDefault(); var v = $('ccA').value.trim();
    if (!v) { say('Type an address, for example "2550 W 10th Ave, Vancouver".'); return; }
    $('ccA').blur(); geocode(v);
  });
  $('ccA').addEventListener('focus', function () { load(); }, {once: true});
  $('ccNear').onclick = function () {
    var b = this; if (!navigator.geolocation) { say('Your browser can\'t share your location. Type your address instead.'); return; }
    b.textContent = 'Finding you...'; load();
    navigator.geolocation.getCurrentPosition(function (pos) {
      b.textContent = 'Use my location';
      setMe(pos.coords.latitude, pos.coords.longitude, 'you', '');
    }, function () { b.textContent = 'Use my location'; say('Location is blocked in your browser. Type your address instead.'); }, {timeout: 10000, maximumAge: 600000});
  };
  CITY.onchange = function () { me = null; meCity = ''; meLabel = ''; shown = 20; load(render); };
  var t; Q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { shown = 20; load(render); }, 150); });
  TOOL.querySelectorAll('.sr-chip[data-f]').forEach(function (b) {
    b.onclick = function () { var f = b.dataset.f; filt[f] = !filt[f]; b.setAttribute('aria-pressed', !!filt[f]); shown = 20; load(render); };
  });
  TOOL.querySelectorAll('.sr-chip[data-age]').forEach(function (b) {
    b.onclick = function () { var a = b.dataset.age; ages[a] = !ages[a]; b.setAttribute('aria-pressed', !!ages[a]); shown = 20; load(render); };
  });
  MORE.onclick = function () { shown += 20; render(); };
  // links like /childcare/?city=Surrey&ten=1 open the full list with those filters
  try {
    var p = new URLSearchParams(location.search);
    if (p.get('city')) CITY.value = p.get('city');
    if (p.get('q')) Q.value = p.get('q');
    if (p.get('ten') === '1') { filt.ten = true; var tb = TOOL.querySelector('[data-f=ten]'); if (tb) tb.setAttribute('aria-pressed', 'true'); }
    if (p.get('city') || p.get('q') || p.get('ten') === '1' || location.hash === '#ccAll') showAll(false);
  } catch (e) {}
})();
