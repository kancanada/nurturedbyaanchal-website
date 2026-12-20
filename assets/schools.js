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
  var BCOL = {wa: '#3F5A3A', a: '#6E8B5E', av: '#9DAFBB', b: '#D8B25A', wb: '#B8862F', few: '#C8C8C0'};
  function chip(s) { var k = SRW.key(s); return '<span class="sr-v v-' + k + '">' + esc(W.chip[k]) + '</span>'; }
  var W = window.SR_WORDS;
  function yl(y) { var m = String(y).match(/^(\d{4})\/\d{2}(\d{2})$/); return m ? m[1] + '-' + m[2] : y; }  // 2025/2026 -> 2025-26

  function spark(tr) {
    var ys = D.meta.years, pts = ys.map(function (y) { return tr[y]; });
    var vals = pts.filter(function (v) { return v != null; });
    if (vals.length < 2) return '';
    var lo = Math.min.apply(null, vals.concat([0])), hi = Math.max.apply(null, vals.concat([0])), span = (hi - lo) || 1, W2 = 120, H = 34;
    var xy = []; pts.forEach(function (v, i) { if (v != null) xy.push([i * (W2 / (ys.length - 1)), H - 3 - (v - lo) / span * (H - 6)]); });
    var zero = H - 3 - (0 - lo) / span * (H - 6);
    return '<svg class="sr-spark" viewBox="0 0 ' + W2 + ' ' + H + '" role="img" aria-label="Five-year trend against the B.C. average">' +
      '<line x1="0" x2="' + W2 + '" y1="' + zero.toFixed(1) + '" y2="' + zero.toFixed(1) + '" class="sr-zero"/>' +
      '<polyline points="' + xy.map(function (p) { return p[0].toFixed(1) + ',' + p[1].toFixed(1); }).join(' ') + '"/>' +
      '<circle cx="' + xy[xy.length - 1][0].toFixed(1) + '" cy="' + xy[xy.length - 1][1].toFixed(1) + '" r="3"/></svg>';
  }

  function detail(s) {
    var p = D.meta.prov, x = SRW.subj(s, p), tr = SRW.trend(s, D.meta.years), few = SRW.few(s);
    var rows = few ? '' : '<ul class="sr-plain">' +
      '<li><b>Overall, last 3 school years:</b> ' + esc(SRW.label(s)) + '</li>' +
      '<li><b>Reading, ' + yl(D.meta.last) + ':</b> ' + (x.r ? x.r[3].charAt(0).toUpperCase() + x.r[3].slice(1) : 'Not reported') + '</li>' +
      '<li><b>Math, ' + yl(D.meta.last) + ':</b> ' + (x.m ? x.m[3].charAt(0).toUpperCase() + x.m[3].slice(1) : 'Not reported') + '</li>' +
      '<li><b>Trend:</b> ' + (tr ? tr + (tr === 'Steady' ? ' over five years' : ' over five years') : 'Not enough years to show one') + '</li></ul>';
    var facts = [s.t === 'I' ? 'Independent (tuition)' : 'Public'];
    if (s.k12) facts.push('Includes secondary grades');
    if (me && s.lat != null) facts.push(s._d.toFixed(1) + ' km away');
    if (s.fi) facts.push('French immersion'); if (s.fr) facts.push('Francophone program');
    facts.push(s.dn ? 'SD' + parseInt(s.dn, 10) + ' ' + esc(s.d) : esc(s.c));
    var cells = [['L4', 'Grade 4 reading'], ['N4', 'Grade 4 math'], ['L7', 'Grade 7 reading'], ['N7', 'Grade 7 math']].map(function (t) {
      var v = s.cl[t[0]]; return '<li>' + t[1] + ': ' + (v == null ? 'not reported' : SRW.testWords(v, p[t[0]]) + ' <small>(' + v + ', B.C. ' + p[t[0]] + ')</small>') + '</li>'; }).join('');
    var part = s.p == null ? 'Not reported (small numbers are hidden)' : s.p + '% of ' + s.ex + ' expected students';
    var maps = 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(s.n + ', ' + s.a + ', ' + s.c + ' BC');
    return '<div class="sr-detail"><p class="sr-sent">' + esc(SRW.sentence(s, p, yl(D.meta.last))) + '</p>' + rows +
      (SRW.low(s) ? '<p class="sr-caution">Only ' + s.p + '% of expected students wrote the tests, so treat these results with care.</p>' : '') +
      (s.full ? '<p class="sr-warn">The VSB listed this school as full for 2026-27. Full schools for 2027-28 are named January 31, 2027.</p>' : '') +
      '<p class="sr-facts">' + facts.join(' · ') + '</p>' +
      '<p class="sr-links"><a class="btn" href="/schools/' + s.slug + '/">Open school page</a><a href="' + maps + '" target="_blank" rel="noopener">Map and directions</a>' +
      '<label class="sr-cmpbox"><input type="checkbox" data-cmp="' + s.id + '"' + (cmp.indexOf(s.id) > -1 ? ' checked' : '') + '> Compare</label></p>' +
      '<details class="sr-more-d"><summary>See test details</summary><ul class="sr-testw">' + cells + '</ul>' +
      '<p class="sr-sub">What this shows: the FSA is a provincial reading and math test in Grades 4 and 7. It\'s a snapshot, not the whole school. Results are for ' + yl(D.meta.last) + '.</p>' +
      '<p class="sr-trend">' + spark(s.tr) + '<span>Gap from the B.C. average by year: ' + D.meta.years.map(function (y) { return s.tr[y] == null ? '' : '<b>' + y + '</b> ' + sg(s.tr[y]); }).filter(Boolean).join(' · ') + '</span></p>' +
      '<p class="sr-sub">Wrote the tests: ' + part + '. Rank: #' + s.r + ' of ' + D.meta.n.toLocaleString() + ' in B.C.' + (s.cr && s.cn > 1 ? ', #' + s.cr + ' of ' + s.cn + ' in ' + esc(s.c) : '') + '. <a href="/schools/how-ratings-work/">How ratings work</a></p></details></div>';
  }

  function card(s) {
    var flags = [];
    if (s.fi) flags.push('<span class="sr-tag">French immersion</span>');
    if (s.full) flags.push('<span class="sr-tag warn">Full 2026-27</span>');
    if (s.ol) flags.push('<span class="sr-tag">Online school</span>');
    if (s.k12) flags.push('<span class="sr-tag">Includes secondary grades</span>');
    if (SRW.low(s)) flags.push('<span class="sr-tag">Fewer students wrote</span>');
    var dist = me && s.lat != null ? ' · ' + s._d.toFixed(1) + ' km' : '';
    return '<li class="sr-card' + (open === s.id ? ' is-open' : '') + '" id="school-' + s.id + '">' +
      '<button type="button" class="sr-head" aria-expanded="' + (open === s.id) + '" data-id="' + s.id + '">' +
      '<span class="sr-main"><span class="sr-name">' + esc(s.n) + '</span>' + chip(s) +
      '<span class="sr-meta">' + (s.t === 'I' ? 'Independent' : 'Public') + ' · ' + (s.ol ? 'Online · ' : '') + esc(s.c) + dist + '</span>' +
      (flags.length ? '<span class="sr-meta2">' + flags.join('') + '</span>' : '') + '</span>' +
      '<span class="sr-chev" aria-hidden="true"></span></button>' + (open === s.id ? detail(s) : '') + '</li>';
  }

  function current() {
    var q = Q.value.trim().toLowerCase(), c = CITY.value, byAddr = !!addr && !q;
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
    var byAddr = !!addr && !Q.value.trim();
    var where = byAddr ? 'nearest to ' + esc(addr.label) : Q.value.trim() ? 'matching "' + esc(Q.value.trim()) + '"' + (list.length ? '' : '. To search by address, add a street number and press Enter') : CITY.value === 'online' ? 'that are online schools' : CITY.value === 'metro' ? 'in Metro Vancouver' : CITY.value ? 'in ' + esc(CITY.value) : 'in B.C.';
    COUNT.innerHTML = '<b>' + list.length + '</b> ' + (list.length === 1 ? 'school ' : 'schools ') + where + (!byAddr && SORT.value === 'near' && me ? ', nearest first' : SORT.value === 's' ? ', best results first' : '');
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
  function compare() { location.href = '/schools/compare/?ids=' + cmp.join(','); }

  function plot(list) {
    layer.clearLayers();
    var pts = [];
    list.filter(function (s) { return s.lat != null; }).slice(0, 400).forEach(function (s) {
      var m = L.circleMarker([s.lat, s.lng], {radius: 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: BCOL[SRW.key(s)]});
      m.bindPopup('<b>' + esc(s.n) + '</b><br>' + esc(SRW.label(s)) + '<br><a href="#school-' + s.id + '" data-open="' + s.id + '">See details</a>');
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
  var lfWait = null;
  function withLeaflet(fn) {
    if (window.L && L.map) { fn(); return; }
    if (lfWait) { lfWait.push(fn); return; }
    lfWait = [fn];
    var sc = document.createElement('script');
    sc.src = 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';
    sc.onload = function () { var w = lfWait; lfWait = null; w.forEach(function (f) { f(); }); };
    sc.onerror = function () { lfWait = null; var b = $('srMap'); if (b) b.innerHTML = '<p class="sr-count">The map couldn\'t load. The list below still works.</p>'; };
    document.head.appendChild(sc);
  }
  var mapLoading = false;
  function loadMap() {
    var box = $('srMap'), wrap = $('srMapWrap');
    if (wrap.hidden) { toggleMap(); return; }
    if (map || mapLoading) return; mapLoading = true; load();
    withLeaflet(function () {
      var ph = box.querySelector('.sr-mapload'); if (ph) ph.remove();
      map = L.map(box, {scrollWheelZoom: false}).setView([49.2, -122.95], 9);  // start on Metro Vancouver so tiles show before the school list arrives
      tiles(map);
      layer = L.layerGroup().addTo(map); if (D) plot(current());
    });
  }

  function openSchool(id) {
    var s = byId[id]; if (!s) return;
    if (ALL.hidden) showAll(false);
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
  // ---- "See all schools and filters": the map, filters and full list stay folded until a parent asks ----
  var ALL = $('srAll'), ALLBTN = $('srAllBtn');
  function showAll(scroll) {
    if (!ALL.hidden) { if (scroll) ALL.scrollIntoView({behavior: 'smooth', block: 'start'}); return; }
    ALL.hidden = false; ALLBTN.setAttribute('aria-expanded', 'true'); ALLBTN.textContent = 'Hide the full list';
    load(); render(); loadMap();
    if (scroll) setTimeout(function () { ALL.scrollIntoView({behavior: 'smooth', block: 'start'}); }, 60);
  }
  ALLBTN.onclick = function () {
    if (ALL.hidden) showAll(false);
    else { ALL.hidden = true; ALLBTN.setAttribute('aria-expanded', 'false'); ALLBTN.textContent = 'See all schools and filters'; }
  };
  var byName = $('srByName'); if (byName) byName.onclick = function (e) { e.preventDefault(); showAll(true); setTimeout(function () { Q.focus(); }, 300); };

  // ---- catchment (Vancouver and Surrey boundary files) and the answer panel ----
  var catchF = null, picks = [], CATCH_DATA = {}, LOCATORS = window.SR_LOCATORS || {}, REG = window.SR_REG || {};
  function inRing(pt, ring) { var x = pt[0], y = pt[1], ins = false;
    for (var i = 0, j = ring.length - 1; i < ring.length; j = i++) { var xi = ring[i][0], yi = ring[i][1], xj = ring[j][0], yj = ring[j][1];
      if (((yi > y) != (yj > y)) && (x < (xj - xi) * (y - yi) / (yj - yi) + xi)) ins = !ins; } return ins; }
  function inPoly(pt, geom) { var polys = geom.type === 'Polygon' ? [geom.coordinates] : geom.type === 'MultiPolygon' ? geom.coordinates : [];
    return polys.some(function (p) { return inRing(pt, p[0]) && !p.slice(1).some(function (h) { return inRing(pt, h); }); }); }
  var CATCH_FILES = {
    '36': {file: '/data/catchments/surrey-elementary.geojson', who: 'Surrey Schools',
           src: 'Catchment boundaries: contains information licensed under the Open Government Licence – City of Surrey.'},
    '39': {file: '/data/catchments/vancouver-elementary.geojson', who: 'the Vancouver School Board',
           src: 'Catchment boundaries: Vancouver School Board, 2026 elementary catchment boundary files.'}
  };
  function nice(n) { return n === n.toUpperCase() ? n.replace(/\b\w+/g, function (w) { return w.charAt(0) + w.slice(1).toLowerCase(); }) : n; }
  var wide = false;
  var RANK = {wa: 5, a: 4, av: 3, b: 2, wb: 1, few: 0};
  function better(a, b) { return RANK[SRW.key(b)] - RANK[SRW.key(a)] || b.s - a.s || a._d - b._d; }
  function goodNear(type, skip, max) {
    var pool = S.filter(function (s) { return s.lat != null && s.t === type && !s.ol && !s.k12 && !SRW.few(s) && s.id !== skip && RANK[SRW.key(s)] >= 3; });
    var within = function (k) { return pool.filter(function (s) { return s._d <= k; }); };
    var l = within(3); wide = false; if (l.length < 3) { l = within(5); wide = true; }
    return l.sort(better).slice(0, max);
  }
  function row(s) {
    return '<li><a href="/schools/' + s.slug + '/">' + esc(s.n) + '</a>' + chip(s) +
      '<span class="sr-why">' + s._d.toFixed(1) + ' km' + (SRW.trend(s, D.meta.years) ? ' · ' + SRW.trend(s, D.meta.years) : '') + ' · Last tests: ' + esc(SRW.reason(s, D.meta.prov).replace(/^(\w)/, function (c) { return c.toLowerCase(); })) + (s.fi ? ' · French immersion' : '') + '</span></li>';
  }
  function head(s, badge) {
    if (!s) return '';
    return '<div class="sr-mine"><p class="sr-badge">' + badge + '</p><p class="sr-catch-name"><a href="/schools/' + s.slug + '/">' + esc(s.n) + '</a></p>' + chip(s) +
      '<p class="sr-facts"><b>Last 3 school years:</b> ' + esc(SRW.label(s)) + (SRW.trend(s, D.meta.years) ? ' · ' + SRW.trend(s, D.meta.years) : '') + '</p>' +
      '<p class="sr-sent">' + esc(SRW.sentence(s, D.meta.prov, yl(D.meta.last))) + '</p>' +
      '<p class="sr-facts">' + s._d.toFixed(1) + ' km from your address' + (s.fi ? ' · French immersion' : '') + (s.full ? ' · <span class="sr-tag warn">Full for 2026-27</span>' : '') + '</p>' +
      (SRW.low(s) ? '<p class="sr-caution">Only ' + s.p + '% of expected students wrote the tests, so treat these results with care.</p>' : '') + '</div>';
  }
  function answer(o) {
    // o: {dn, catchS, catchName, inside, who, loc, src, near}
    var dn = o.dn, reg = REG[dn], h = '<h2 class="sr-ans-h">Schools for ' + esc(addr ? addr.label : 'your location') + '</h2><div class="sr-ans-grid"><div>';
    if (o.catchS || o.catchName) {
      h += o.catchS ? head(o.catchS, 'Your catchment school') :
        '<div class="sr-mine"><p class="sr-badge">Your catchment school</p><p class="sr-catch-name">' + esc(o.catchName) + '</p><p class="sr-sub">No provincial test results in our data yet.</p></div>';
      h += '<p class="sr-catch-warn">Catchments change and living here doesn\'t guarantee a spot.' + (o.loc ? ' <a href="' + o.loc + '" rel="noopener" target="_blank">Confirm with ' + o.who + '</a>.' : '') + '</p>';
    } else if (o.near) {
      h += head(o.near, 'Closest public school');
      h += '<p class="sr-catch-warn">' + (o.inside === false ? 'This address isn\'t inside a catchment on our map. ' : 'We don\'t have ' + esc(o.near.d) + '\'s catchment map yet. Your catchment school is usually, but not always, the closest. ') +
        (o.loc ? '<a href="' + o.loc + '" rel="noopener" target="_blank">Check with ' + esc(o.near.d) + ' School District</a>.' : 'Check with your school district.') + '</p>';
    }
    var skip = o.catchS ? o.catchS.id : o.near ? o.near.id : '';
    picks = goodNear('P', skip, 5);
    h += '<h3>Good public schools near you</h3>' + (picks.length && wide ? '<p class="sr-sub">Fewer than 3 within 3 km, so these are within 5 km.</p>' : '');
    h += picks.length ? '<ol class="sr-picks">' + picks.map(row).join('') + '</ol>' :
      '<p class="sr-sub">No public school within 5 km scores at or above the B.C. average. <button type="button" class="sr-link" data-all>See every school near you</button></p>';
    var ind = goodNear('I', '', 3);
    if (ind.length) h += '<h3 class="sr-ind-h">Independent schools nearby <small>(tuition)</small></h3><ol class="sr-picks sr-ind">' + ind.map(row).join('') + '</ol>';
    // can my child get in?
    var cs = o.catchS;
    h += '<div class="sr-getin"><h3>Can my child get in?</h3><ul>' +
      (o.catchS || o.catchName ? '<li>Children who live in the catchment get first priority for kindergarten at their catchment school.</li>' : '<li>Children get first priority for kindergarten at their catchment school.</li>') +
      '<li>For any other public school you\'d apply as a cross-boundary student. Spaces depend on room. <a href="/schools/guides/catchment-and-cross-boundary/">How catchments and cross-boundary requests work</a></li>' +
      (reg ? '<li>' + reg + '</li>' : '<li><a href="/schools/guides/kindergarten-registration-bc/">Kindergarten registration dates by district</a></li>') +
      ((cs && cs.fi) || picks.some(function (s) { return s.fi; }) ? '<li>French immersion usually has its own application, and some districts use a lottery. <a href="/schools/guides/french-immersion-bc/">French immersion in B.C.</a></li>' : '') +
      '</ul></div>';
    h += '<p class="sr-ans-go"><button type="button" class="btn" data-all>See all schools on a map</button></p>' + (o.src ? '<p class="sr-catch-src">' + o.src + '</p>' : '') + '</div>';
    h += '<div class="sr-mini" id="srMini" aria-hidden="true"></div></div>';
    showCatch(h); mini();
    $('srCatch').scrollIntoView({behavior: 'smooth', block: 'start'});
  }
  function showCatch(html) { var b = $('srCatch'); b.innerHTML = html; b.hidden = !html; }
  // small map beside the answer on wide screens: home, catchment outline and the picks
  var miniMap = null;
  function mini() {
    var box = $('srMini'); if (!box || !matchMedia('(min-width:900px)').matches) return;
    withLeaflet(function () {
      if (miniMap) { miniMap.remove(); miniMap = null; }
      miniMap = L.map(box, {scrollWheelZoom: false, zoomControl: false}); tiles(miniMap);
      var pts = [[me.lat, me.lng]];
      L.circleMarker([me.lat, me.lng], {radius: 7, color: '#141414', fillColor: '#EEF5C2', fillOpacity: 1}).addTo(miniMap);
      picks.forEach(function (s) { L.circleMarker([s.lat, s.lng], {radius: 6, weight: 1, color: '#fff', fillOpacity: .9, fillColor: BCOL[SRW.key(s)]}).bindTooltip(s.n).addTo(miniMap); pts.push([s.lat, s.lng]); });
      if (catchF) { var g = L.geoJSON(catchF, {style: {color: '#2d2d1f', weight: 2, fillColor: '#EEF5C2', fillOpacity: .25}}).addTo(miniMap); var b = g.getBounds(); pts.push(b.getNorthEast()); pts.push(b.getSouthWest()); }
      miniMap.fitBounds(pts, {padding: [20, 20], maxZoom: 15});
    });
  }
  function findSchools(locality) {
    catchF = null;
    var near = S.filter(function (s) { return s.lat != null && s.t === 'P' && !s.ol && !s.k12; }).sort(function (a, b) { return a._d - b._d; })[0];
    var dn = /^surrey$/i.test(locality) ? '36' : /^vancouver$/i.test(locality) ? '39' : (near && near.dn ? String(parseInt(near.dn, 10)) : '');
    var cf = CATCH_FILES[dn], loc = LOCATORS[dn];
    if (cf) {
      var go = function (g) {
        var hit = g.features.filter(function (f) { return inPoly([me.lng, me.lat], f.geometry); })[0];
        if (!hit) { answer({dn: dn, near: near, inside: false, loc: loc, who: cf.who}); return; }
        catchF = hit; var p = hit.properties, s = p.id && byId[p.id];
        answer({dn: dn, catchS: s || null, catchName: s ? '' : nice(p.SCHOOL_NAME), loc: loc, who: cf.who, src: cf.src});
        if (map) plot(current());
      };
      if (CATCH_DATA[dn]) go(CATCH_DATA[dn]);
      else fetch(cf.file).then(function (r) { return r.json(); }).then(function (g) { CATCH_DATA[dn] = g; go(g); })
        .catch(function () { answer({dn: dn, near: near, loc: loc}); });
      return;
    }
    answer({dn: dn, near: near, loc: loc});
  }
  function setMe(lat, lng) {
    me = {lat: lat, lng: lng};
    S.forEach(function (s) { s._d = s.lat == null ? 9999 : km(me, s); });
    SORT.querySelector('[value=near]').disabled = false; SORT.value = 'near'; CITY.value = ''; shown = 25;
  }
  var A = $('srA'), AMSG = $('srAMsg');
  function say(t) { AMSG.textContent = t; AMSG.hidden = !t; }
  function whenData(fn) { if (D) fn(); else { load(); var n = 0, iv = setInterval(function () { if (D || ++n > 100) { clearInterval(iv); if (D) fn(); } }, 100); } }
  function geocode(v) {
    say('Finding that address...');
    fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(v))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || !f.geometry || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') { say('We couldn\'t find that address in B.C. Try adding the city, for example "123 Main St, Burnaby".'); return; }
        whenData(function () {
          say(''); addr = {q: v, label: f.properties.fullAddress.replace(/, BC$/, '')}; Q.value = '';
          setMe(f.geometry.coordinates[1], f.geometry.coordinates[0]);
          findSchools(f.properties.localityName || '');
          if (!ALL.hidden) render();
        });
      }).catch(function () { say('Address search isn\'t working right now. Try "Use my location", or search a school by name.'); });
  }
  $('srAForm').addEventListener('submit', function (e) {
    e.preventDefault(); var v = A.value.trim();
    if (!v) { say('Type your home address, for example "2550 W 10th Ave, Vancouver".'); return; }
    if (!/\d/.test(v)) { say('Add your street number, for example "2550 W 10th Ave, Vancouver". To find a school by name, use "Search a school by name".'); return; }
    A.blur(); geocode(v);
  });
  A.addEventListener('focus', load, {once: true});
  $('srForm').addEventListener('submit', function (e) { e.preventDefault(); render(); Q.blur(); });
  var t; Q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(function () { shown = 25; render(); }, 150); });
  CITY.onchange = SORT.onchange = function () { shown = 25; render(); };
  document.querySelectorAll('.sr-chip[data-f]').forEach(function (b) {
    b.onclick = function () { var f = b.dataset.f; filt[f] = !filt[f]; b.setAttribute('aria-pressed', filt[f]); shown = 25; render(); };
  });
  $('srNear').onclick = function () {
    var b = this; if (!navigator.geolocation) { say('Your browser can\'t share your location. Type your address instead.'); return; }
    b.textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (pos) {
      whenData(function () { b.textContent = 'Use my location'; addr = null; setMe(pos.coords.latitude, pos.coords.longitude); findSchools(''); if (!ALL.hidden) render(); });
    }, function () { b.textContent = 'Use my location'; say('Location is blocked in your browser. Type your address instead.'); }, {timeout: 10000, maximumAge: 600000});
  };
  $('srCatch').addEventListener('click', function (e) { if (e.target.closest('[data-all]')) { showAll(true); render(); if (map) plot(current()); } });

  // the first 25 schools are already in the page; the full list loads on first use (or at once for links with ?city=, ?q= or #school-)
  var loading = false;
  function load() {
    if (loading) return; loading = true;
    fetch(window.SR_DATA).then(function (r) { return r.json(); }).then(function (d) {
    D = d; S = d.schools; S.forEach(function (s) { byId[s.id] = s; });
    if (map && layer) plot(current());
    var p = null;
    try { p = new URLSearchParams(location.search);
      if (p.get('city') != null) CITY.value = p.get('city');
      if (p.get('q')) Q.value = p.get('q');
      if (p.get('sort')) SORT.value = p.get('sort'); } catch (e) {}
    var h = location.hash.match(/^#school-(\w+)/);
    var linked = p && (p.get('city') != null || p.get('q'));
    if (h && byId[h[1]]) { showAll(false); openSchool(h[1]); }
    else if (linked) { showAll(true); if (p.get('map') === '0') toggleMap(); }
    else if (want) render();
  }).catch(function () { loading = false; say('The school list couldn\'t load. Please refresh the page.'); });
  }
  ['pointerdown', 'focusin', 'keydown', 'touchstart'].forEach(function (e) { $('tool').addEventListener(e, load, {passive: true, capture: true}); });
  if (/[?&](city|q)=/.test(location.search) || /^#school-/.test(location.hash)) load();
})();
