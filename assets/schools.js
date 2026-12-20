/* B.C. school rankings tool. Data: /data/bc-schools-fsa.json (built by _tools/schools_data.py). */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var Q = $('srQ'), CITY = $('srCity'), SORT = $('srSort'), LIST = $('srList'), COUNT = $('srCount'), MORE = $('srMore');
  if (!LIST) return;
  var METRO = ['Vancouver','Burnaby','Surrey','Richmond','Coquitlam','North Vancouver','West Vancouver','New Westminster','Port Coquitlam','Port Moody','Delta','Langley','White Rock','Maple Ridge','Pitt Meadows'];
  var TESTS = [['L4','Grade 4 literacy'],['N4','Grade 4 numeracy'],['L7','Grade 7 literacy'],['N7','Grade 7 numeracy']];
  var want = false, D, S = [], byId = {}, shown = 25, me = null, addr = null, cmp = [], filt = {P:false, I:false, fi:false}, map = null, layer = null, open = null;

  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function sg(v) { v = Math.round(v); return v > 0 ? '+' + v : String(v).replace('-', '−'); }
  function km(a, b) { var R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dn = (b.lng - a.lng) * r;
    var x = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dn / 2) * Math.sin(dn / 2);
    return 2 * R * Math.asin(Math.sqrt(x)); }
  function tone(r) { return r >= 8 ? 'hi' : r >= 6 ? 'up' : r >= 4 ? 'mid' : 'lo'; }

  function spark(tr) {
    var ys = D.meta.years, pts = ys.map(function (y) { return tr[y]; });
    var vals = pts.filter(function (v) { return v != null; });
    if (vals.length < 2) return '';
    var lo = Math.min.apply(null, vals.concat([0])), hi = Math.max.apply(null, vals.concat([0])), span = (hi - lo) || 1, W = 120, H = 34;
    var xy = []; pts.forEach(function (v, i) { if (v != null) xy.push([i * (W / (ys.length - 1)), H - 3 - (v - lo) / span * (H - 6)]); });
    var zero = H - 3 - (0 - lo) / span * (H - 6);
    return '<svg class="sr-spark" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Five-year trend against the B.C. average">' +
      '<line x1="0" x2="' + W + '" y1="' + zero.toFixed(1) + '" y2="' + zero.toFixed(1) + '" class="sr-zero"/>' +
      '<polyline points="' + xy.map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' ') + '"/>' +
      '<circle cx="' + xy[xy.length - 1][0].toFixed(1) + '" cy="' + xy[xy.length - 1][1].toFixed(1) + '" r="3"/></svg>';
  }

  function bar(v) { // gap vs B.C. on a -200..+200 scale, centred
    var w = Math.min(50, Math.abs(v) / 200 * 50);
    return '<span class="sr-bar"><span class="sr-bar-c"></span><span class="sr-bar-f ' + (v >= 0 ? 'pos' : 'neg') + '" style="' + (v >= 0 ? 'left:50%' : 'right:50%') + ';width:' + w.toFixed(1) + '%"></span></span>';
  }

  function detail(s) {
    var p = D.meta.prov, cells = TESTS.map(function (t) {
      var v = s.cl[t[0]]; if (v == null) return '<tr><th scope="row">' + t[1] + '</th><td colspan="2">Not reported</td></tr>';
      return '<tr><th scope="row">' + t[1] + '</th><td>' + v + ' <small>vs ' + p[t[0]] + '</small></td><td>' + bar(v - p[t[0]]) + '</td></tr>';
    }).join('');
    var part = s.p == null ? 'Not reported (small numbers are hidden)' : s.p + '% of ' + s.ex + ' expected students wrote it';
    var maps = 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(s.n + ', ' + s.a + ', ' + s.c + ' BC');
    return '<div class="sr-detail"><table class="sr-tests"><caption>' + D.meta.last + ' average scores (B.C. average in small type)</caption>' + cells + '</table>' +
      '<p class="sr-trend">' + spark(s.tr) + '<span>Five-year trend vs B.C. average: ' + D.meta.years.map(function (y) { return s.tr[y] == null ? '' : '<b>' + y + '</b> ' + sg(s.tr[y]); }).filter(Boolean).join(' · ') + '</span></p>' +
      '<p><b>Wrote the FSA in ' + D.meta.last + ':</b> ' + part + (s.p != null && s.p < 70 ? '. <em>Results may say less about the whole school.</em>' : '') + '</p>' +
      '<p><b>District:</b> ' + esc(s.dn ? 'SD' + parseInt(s.dn, 10) + ' ' + s.d : 'Independent school') + (s.fi ? ' · Offers French immersion' : '') + (s.fr ? ' · Francophone program' : '') + '</p>' +
      (s.full ? '<p class="sr-warn">The VSB listed this school as full for 2026-27. Full schools for 2027-28 are named January 31, 2027.</p>' : '') +
      '<p class="sr-links"><a href="/schools/' + s.slug + '/">Full school page</a><a href="' + maps + '" target="_blank" rel="noopener">Map and directions</a>' +
      '<label class="sr-cmpbox"><input type="checkbox" data-cmp="' + s.id + '"' + (cmp.indexOf(s.id) > -1 ? ' checked' : '') + '> Add to compare</label></p></div>';
  }

  function card(s) {
    var flags = [];
    if (s.fi) flags.push('<span class="sr-tag">French immersion</span>');
    if (s.full) flags.push('<span class="sr-tag warn">Full 2026-27</span>');
    if (s.ol) flags.push('<span class="sr-tag">Online school</span>');
    if (s.k12) flags.push('<span class="sr-tag">Includes secondary grades</span>');
    if (s.ex < 20) flags.push('<span class="sr-tag">Small sample: ' + s.ex + ' tested</span>');
    if (s.p != null && s.p < 70) flags.push('<span class="sr-tag">' + s.p + '% wrote</span>');
    var dist = me && s.lat != null ? ' · ' + s._d.toFixed(1) + ' km' : '';
    var where = s.ol ? 'Online · ' + esc(s.c) : s.cr && s.cn > 1 ? '#' + s.cr + ' of ' + s.cn + ' in ' + esc(s.c) : esc(s.c);
    return '<li class="sr-card t-' + tone(s.rt) + (open === s.id ? ' is-open' : '') + '" id="school-' + s.id + '">' +
      '<button type="button" class="sr-head" aria-expanded="' + (open === s.id) + '" data-id="' + s.id + '">' +
      '<span class="sr-score"><b>' + s.rt.toFixed(1) + '</b><small>out of 10</small></span>' +
      '<span class="sr-main"><span class="sr-name">' + esc(s.n) + '</span>' +
      '<span class="sr-meta">' + (s.t === 'I' ? 'Independent' : 'Public') + ' · ' + where + dist + '</span>' +
      '<span class="sr-meta2">#' + s.r + ' of ' + D.meta.n.toLocaleString() + ' in B.C.' + (flags.length ? ' ' + flags.join('') : '') + '</span></span>' +
      '<span class="sr-chev" aria-hidden="true"></span></button>' + (open === s.id ? detail(s) : '') + '</li>';
  }

  function current() {
    var q = Q.value.trim().toLowerCase(), c = CITY.value, byAddr = addr && addr.q === Q.value.trim();
    if (byAddr) q = '';
    var out = S.filter(function (s) {
      if (q && s.n.toLowerCase().indexOf(q) < 0) return false;
      if (byAddr && s.lat == null) return false;
      if (!q && !byAddr) {
        if (c === 'online') { if (!s.ol) return false; }
        else if (c) { if (s.ol) return false; if (c === 'metro' && METRO.indexOf(s.c) < 0) return false; if (c !== 'metro' && s.c !== c) return false; }
      }
      if (filt.P !== filt.I) { if (filt.P && s.t !== 'P') return false; if (filt.I && s.t !== 'I') return false; }
      if (filt.fi && !s.fi) return false;
      return true;
    });
    var k = SORT.value;
    out.sort(k === 'n' ? function (a, b) { return a.n.localeCompare(b.n); } :
             k === 'imp' ? function (a, b) { return (b.imp == null ? -999 : b.imp) - (a.imp == null ? -999 : a.imp); } :
             (k === 'near' || byAddr) && me ? function (a, b) { return a._d - b._d; } : function (a, b) { return ok(b) - ok(a) || b.s - a.s; });
    return out;
  }

  function ok(s) { return s.ol || s.k12 || s.ex < 20 ? 0 : 1; }   // small samples, online and secondary campuses go after the ranked schools
  function render() {
    if (!D) { want = true; return; }
    var list = current();
    LIST.innerHTML = list.slice(0, shown).map(card).join('');
    var byAddr = addr && addr.q === Q.value.trim();
    var where = byAddr ? 'nearest to ' + esc(addr.label) : Q.value.trim() ? 'matching "' + esc(Q.value.trim()) + '"' + (list.length ? '' : '. To search by address, add a street number and press Enter') : CITY.value === 'online' ? 'that are online schools' : CITY.value === 'metro' ? 'in Metro Vancouver' : CITY.value ? 'in ' + esc(CITY.value) : 'in B.C.';
    COUNT.innerHTML = '<b>' + list.length + '</b> ' + (list.length === 1 ? 'school ' : 'schools ') + where + (SORT.value === 'imp' ? ', biggest gains first' : !byAddr && SORT.value === 'near' && me ? ', nearest first' : '');
    MORE.hidden = list.length <= shown;
    if (map) plot(list);
    sync();
  }

  function sync() {
    try {
      var u = new URL(location.href), p = u.searchParams;
      CITY.value ? p.set('city', CITY.value) : p.delete('city');
      Q.value.trim() ? p.set('q', Q.value.trim()) : p.delete('q');
      SORT.value !== 's' && SORT.value !== 'near' ? p.set('sort', SORT.value) : p.delete('sort');
      history.replaceState(null, '', u.pathname + (p.toString() ? '?' + p : '') + u.hash);
    } catch (e) {}
  }

  try { cmp = (JSON.parse(localStorage.getItem('nba-cmp') || '[]') || []).slice(0, 3); } catch (e) { cmp = []; }
  function cmpBar() {
    try { localStorage.setItem('nba-cmp', JSON.stringify(cmp)); } catch (e) {}
    var b = $('srCmp'); b.hidden = cmp.length === 0;
    $('srCmpN').textContent = cmp.length + ' of 3 schools picked';
  }
  function compare() {
    location.href = '/schools/compare/?ids=' + cmp.join(','); return;
    var rows = cmp.map(function (id) { return byId[id]; }), p = D.meta.prov;
    var h = '<h2>Compare schools</h2><div class="sr-table-wrap"><table class="sr-ctable"><thead><tr><th></th>' + rows.map(function (s) { return '<th scope="col">' + esc(s.n) + '</th>'; }).join('') + '</tr></thead><tbody>';
    h += '<tr><th scope="row">Rating</th>' + rows.map(function (s) { return '<td><b>' + s.rt.toFixed(1) + '</b>/10</td>'; }).join('') + '</tr>';
    h += '<tr><th scope="row">Rank in B.C.</th>' + rows.map(function (s) { return '<td>#' + s.r + '</td>'; }).join('') + '</tr>';
    TESTS.forEach(function (t) { h += '<tr><th scope="row">' + t[1] + ' <small>(B.C. ' + p[t[0]] + ')</small></th>' + rows.map(function (s) { return '<td>' + (s.cl[t[0]] == null ? 'n/a' : s.cl[t[0]]) + '</td>'; }).join('') + '</tr>'; });
    h += '<tr><th scope="row">Five-year trend</th>' + rows.map(function (s) { return '<td>' + spark(s.tr) + '</td>'; }).join('') + '</tr>';
    h += '<tr><th scope="row">Wrote the FSA</th>' + rows.map(function (s) { return '<td>' + (s.p == null ? 'n/a' : s.p + '%') + '</td>'; }).join('') + '</tr>';
    h += '<tr><th scope="row">Type</th>' + rows.map(function (s) { return '<td>' + (s.t === 'I' ? 'Independent' : 'Public') + '</td>'; }).join('') + '</tr>';
    h += '<tr><th scope="row">French immersion</th>' + rows.map(function (s) { return '<td>' + (s.fi ? 'Yes' : 'No') + '</td>'; }).join('') + '</tr>';
    $('srDlgBody').innerHTML = h + '</tbody></table></div>';
    var d = $('srDlg'); if (d.showModal) d.showModal(); else d.setAttribute('open', '');
  }

  function plot(list) {
    layer.clearLayers();
    var pts = [];
    list.filter(function (s) { return s.lat != null; }).slice(0, 400).forEach(function (s) {
      var m = L.circleMarker([s.lat, s.lng], {radius: 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: s.rt >= 8 ? '#4C6474' : s.rt >= 6 ? '#5F7A8B' : s.rt >= 4 ? '#9DAFBB' : '#C9A227'});
      m.bindPopup('<b>' + esc(s.n) + '</b><br>Rated ' + s.rt.toFixed(1) + ' out of 10 · #' + s.r + ' of ' + D.meta.n.toLocaleString() + ' in B.C.<br><a href="#school-' + s.id + '" data-open="' + s.id + '">See details</a>');
      m.addTo(layer); pts.push([s.lat, s.lng]);
    });
    if (me) { L.circleMarker([me.lat, me.lng], {radius: 7, color: '#141414', fillColor: '#EEF5C2', fillOpacity: 1}).addTo(layer); pts.push([me.lat, me.lng]); }
    if (catchF && addr) {
      var g = L.geoJSON(catchF, {style: {color: '#2d2d1f', weight: 2, fillColor: '#EEF5C2', fillOpacity: .25}}).addTo(layer);
      map.fitBounds(g.getBounds().extend([me.lat, me.lng]), {padding: [20, 20], maxZoom: 15}); return;
    }
    if (pts.length) map.fitBounds(pts, {padding: [20, 20], maxZoom: 14});
  }
  function toggleMap() {
    var wrap = $('srMapWrap'), btn = $('srMapBtn'), on = wrap.hidden;
    wrap.hidden = !on; btn.textContent = on ? 'Hide map' : 'Show map'; btn.setAttribute('aria-expanded', on);
    if (on) { if (map) setTimeout(function () { map.invalidateSize(); }, 50); else loadMap(); }
  }
  // map tiles from openstreetmap.org; re-measure the box once it has settled, so phones don't show a grey map
  function tiles(m) {
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'}).addTo(m);
    [100, 600, 1500].forEach(function (ms) { setTimeout(function () { m.invalidateSize(); }, ms); });
  }
  var mapLoading = false;
  function loadMap() {
    var box = $('srMap'), wrap = $('srMapWrap');
    if (wrap.hidden) { toggleMap(); return; }
    if (map || mapLoading) return; mapLoading = true; load();
    var sc = document.createElement('script');
    sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    sc.onload = function () {
      var ph = box.querySelector('.sr-mapload'); if (ph) ph.remove();
      map = L.map(box, {scrollWheelZoom: false}).setView([49.2, -122.95], 9);  // start on Metro Vancouver so tiles show before the school list arrives
      tiles(map);
      layer = L.layerGroup().addTo(map); plot(current());
    };
    sc.onerror = function () { box.innerHTML = '<p class="sr-count">The map couldn\'t load. The list below still works.</p>'; };
    document.head.appendChild(sc);
  }

  function openSchool(id) {
    var s = byId[id]; if (!s) return;
    open = id;
    var list = current(), i = list.indexOf(s);
    if (i < 0) { Q.value = s.n; CITY.value = ''; list = current(); i = list.indexOf(s); }
    if (i >= shown) shown = i + 1;
    render();
    var el = $('school-' + id); if (el) el.scrollIntoView({behavior: 'smooth', block: 'start'});
  }

  LIST.addEventListener('click', function (e) {
    var h = e.target.closest('.sr-head');
    if (h) { open = open === h.dataset.id ? null : h.dataset.id; render(); return; }
  });
  document.addEventListener('change', function (e) {
    var id = e.target.getAttribute && e.target.getAttribute('data-cmp'); if (!id) return;
    var i = cmp.indexOf(id);
    if (e.target.checked && i < 0) { if (cmp.length >= 3) { e.target.checked = false; alertMax(); return; } cmp.push(id); }
    if (!e.target.checked && i > -1) cmp.splice(i, 1);
    cmpBar();
  });
  function alertMax() { $('srCmpN').textContent = 'You can compare up to 3 schools'; }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-open]');
    if (a) { e.preventDefault(); if (map) map.closePopup(); openSchool(a.getAttribute('data-open')); }
  });
  $('srCmpGo').onclick = compare;
  $('srCmpX').onclick = function () { cmp = []; cmpBar(); render(); };
  cmpBar();
  $('srMapBtn').onclick = toggleMap;
  $('srMap').addEventListener('click', function (e) { if (e.target.closest('.sr-mapload')) loadMap(); });
  MORE.onclick = function () { shown += 25; render(); };
  function looksLikeAddress(v) { return /\d/.test(v) && v.length >= 6; }
  // ---- catchment lookup (Surrey: City of Surrey open data; other districts: link to the district's own locator) ----
  var catchF = null, CATCH_DATA = {}, LOCATORS = window.SR_LOCATORS || {};
  function inRing(pt, ring) { var x = pt[0], y = pt[1], ins = false;
    for (var i = 0, j = ring.length - 1; i < ring.length; j = i++) { var xi = ring[i][0], yi = ring[i][1], xj = ring[j][0], yj = ring[j][1];
      if (((yi > y) != (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) ins = !ins; } return ins; }
  function inPoly(pt, geom) { var polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.type === 'MultiPolygon' ? geom.coordinates : [];
    return polys.some(function (p) { return inRing(pt, p[0]) && !p.slice(1).some(function (h) { return inRing(pt, h); }); }); }
  function nearest5(exclude) {
    return S.filter(function (s) { return s.lat != null && s.t === 'P' && !s.ol && s.id !== exclude; }).sort(function (a, b) { return a._d - b._d; }).slice(0, 5)
      .map(function (s) { return '<li><a href="/schools/' + s.slug + '/">' + esc(s.n) + '</a> <small>' + s._d.toFixed(1) + ' km · ' + s.rt.toFixed(1) + '/10</small></li>'; }).join('');
  }
  function showCatch(html) { var b = $('srCatch'); b.innerHTML = html; b.hidden = !html; }
  var CATCH_FILES = {
    '36': {file: '/data/catchments/surrey-elementary.geojson', who: 'Surrey Schools',
           src: 'Catchment boundaries: contains information licensed under the Open Government Licence – City of Surrey.'},
    '39': {file: '/data/catchments/vancouver-elementary.geojson', who: 'the Vancouver School Board',
           src: 'Catchment boundaries: Vancouver School Board, 2026 elementary catchment boundary files.'}
  };
  function nice(n) { return n === n.toUpperCase() ? n.replace(/\b\w+/g, function (w) { return w.charAt(0) + w.slice(1).toLowerCase(); }) : n; }
  function catchment(locality) {
    catchF = null; showCatch('');
    var near = S.filter(function (s) { return s.lat != null && s.t === 'P' && !s.ol; }).sort(function (a, b) { return a._d - b._d; })[0];
    var dn = /^surrey$/i.test(locality) ? '36' : /^vancouver$/i.test(locality) ? '39' : (near && near.dn ? String(parseInt(near.dn, 10)) : '');
    var warn = '<p class="sr-catch-warn">Catchments change. Confirm with the school district before you register.</p>';
    var cf = CATCH_FILES[dn], loc = LOCATORS[dn];
    if (cf) {
      var go = function (g) {
        var hit = g.features.filter(function (f) { return inPoly([me.lng, me.lat], f.geometry); })[0];
        if (!hit) { showCatch('<h3>Catchment school</h3><p>This address isn\'t inside an elementary catchment on our map.' + (loc ? ' Check with <a href="' + loc + '" rel="noopener" target="_blank">' + cf.who + '</a>.' : '') + '</p>'); return; }
        catchF = hit; var p = hit.properties, s = p.id && byId[p.id];
        var name = s ? '<a href="/schools/' + s.slug + '/">' + esc(s.n) + '</a> <small>' + s.rt.toFixed(1) + ' out of 10</small>' : esc(nice(p.SCHOOL_NAME)) + ' <small>(no provincial test results in our data yet)</small>';
        showCatch('<h3>Your catchment elementary school</h3><p class="sr-catch-name">' + name + '</p>' + warn +
          (loc ? '<p><a href="' + loc + '" rel="noopener" target="_blank">Confirm your catchment with ' + cf.who + '</a></p>' : '') +
          '<h4>5 nearest other public schools</h4><ol class="sr-catch-near">' + nearest5(s ? s.id : '') + '</ol>' +
          '<p class="sr-catch-src">' + cf.src + '</p>');
        if (map) plot(current());
      };
      if (CATCH_DATA[dn]) go(CATCH_DATA[dn]);
      else fetch(cf.file).then(function (r) { return r.json(); }).then(function (g) { CATCH_DATA[dn] = g; go(g); })
        .catch(function () { showCatch('<p>Catchment boundaries couldn\'t load.' + (loc ? ' Check with <a href="' + loc + '">' + cf.who + '</a>.' : '') + '</p>'); });
      return;
    }
    if (loc && near) {
      showCatch('<h3>Find your catchment school</h3><p>We don\'t show this district\'s catchment boundaries yet. Use the district\'s own tool: <a href="' + loc + '" rel="noopener" target="_blank">' + esc(near.d) + ' school district catchment lookup</a>.</p>' + warn +
        '<h4>5 nearest public schools</h4><ol class="sr-catch-near">' + nearest5('') + '</ol>');
    }
  }
  function geocode(v) {
    COUNT.textContent = 'Finding that address...';
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(v))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || !f.geometry || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') { addr = null; COUNT.textContent = 'We couldn\'t find that address in B.C. Try adding the city, for example "123 Main St, Burnaby".'; LIST.innerHTML = ''; return; }
        me = {lat: f.geometry.coordinates[1], lng: f.geometry.coordinates[0]};
        S.forEach(function (s) { s._d = s.lat == null ? 9999 : km(me, s); });
        addr = {q: v, label: f.properties.fullAddress.replace(/, BC$/, '')};
        SORT.querySelector('[value=near]').disabled = false; SORT.value = 'near'; shown = 25; render();
        catchment(f.properties.localityName || '');
        if (!map) loadMap(); else plot(current());
      }).catch(function () { COUNT.textContent = 'Address search isn\'t working right now. Try "Near me" or type a school name.'; });
  }
  $('srForm').addEventListener('submit', function (e) { e.preventDefault(); var v = Q.value.trim(); if (looksLikeAddress(v)) geocode(v); else render(); Q.blur(); });
  var t; Q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { var v = Q.value.trim(); shown = 25; render();
    if (looksLikeAddress(v) && !current().length) { clearTimeout(t); t = setTimeout(function () { if (Q.value.trim() === v) geocode(v); }, 700); } }, 150); });
  CITY.onchange = SORT.onchange = function () { shown = 25; render(); };
  document.querySelectorAll('.sr-chip[data-f]').forEach(function (b) {
    b.onclick = function () { var f = b.dataset.f; filt[f] = !filt[f]; b.setAttribute('aria-pressed', filt[f]); shown = 25; render(); };
  });
  $('srNear').onclick = function () {
    var b = this; if (!navigator.geolocation) { b.textContent = 'Location not available'; return; }
    b.textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (pos) {
      me = {lat: pos.coords.latitude, lng: pos.coords.longitude};
      S.forEach(function (s) { s._d = s.lat == null ? 9999 : km(me, s); });
      SORT.querySelector('[value=near]').disabled = false; SORT.value = 'near'; CITY.value = ''; Q.value = '';
      b.textContent = 'Near me'; b.setAttribute('aria-pressed', 'true'); shown = 25; render();
    }, function () { b.textContent = 'Location blocked'; }, {timeout: 10000, maximumAge: 600000});
  };

  // open the map on the first scroll or tap, so it is there for people but doesn't slow the first load
  var auto = function (ev) { if (ev && ev.target && ev.target.closest && ev.target.closest('#srMapBtn')) return; ['scroll', 'pointerdown', 'keydown'].forEach(function (e) { removeEventListener(e, auto); });
    load(); if (!map && !$('srMapWrap').hidden) loadMap(); };
  ['scroll', 'pointerdown', 'keydown'].forEach(function (e) { addEventListener(e, auto, {passive: true}); });
  // and load it by itself once the map is on screen, after the page has finished loading
  function autoWhenSeen() {
    var box = $('srMap'); if (!box || !('IntersectionObserver' in window)) { setTimeout(auto, 1500); return; }
    var io = new IntersectionObserver(function (es) { if (es.some(function (x) { return x.isIntersecting; })) { io.disconnect(); auto(); } });
    io.observe(box);
  }
  if (document.readyState === 'complete') setTimeout(autoWhenSeen, 800); else addEventListener('load', function () { setTimeout(autoWhenSeen, 800); });
  // the first 25 schools are already in the page; the full list loads on first use (or at once for links with ?city=, ?q= or #school-)
  var loading = false;
  function load() {
    if (loading) return; loading = true;
    fetch(window.SR_DATA).then(function (r) { return r.json(); }).then(function (d) {
    D = d; S = d.schools; S.forEach(function (s) { byId[s.id] = s; });
    if (map && layer) plot(current());  // the map may have opened before the list arrived: add the dots now
    try { var p = new URLSearchParams(location.search);
      if (p.get('city') != null) CITY.value = p.get('city');
      if (p.get('q')) Q.value = p.get('q');
      if (p.get('sort')) SORT.value = p.get('sort'); } catch (e) {}
    var h = location.hash.match(/^#school-(\w+)/);
    if (h && byId[h[1]]) openSchool(h[1]); else if (want || (p && (p.get('city') != null || p.get('q')))) render();
    try { if (p && (p.get('city') != null || p.get('q'))) { $('tool').scrollIntoView(); if (p.get('map') !== '0') loadMap(); } } catch (e) {}
  }).catch(function () { loading = false; COUNT.textContent = 'The school list couldn\'t load. Please refresh the page.'; });
  }
  ['pointerdown', 'focusin', 'keydown', 'touchstart'].forEach(function (e) { $('tool').addEventListener(e, load, {passive: true, capture: true}); });
  if (/[?&](city|q)=/.test(location.search) || /^#school-/.test(location.hash)) load();
})();
