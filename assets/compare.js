/* /schools/compare/: up to 3 schools side by side. Shares the pick list with the search tool (localStorage "nba-cmp"). */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); };
  var S = [], byId = {}, X = {}, me = null, ids = [];
  function save() { try { localStorage.setItem('nba-cmp', JSON.stringify(ids)); } catch (e) {} history.replaceState(null, '', ids.length ? '?ids=' + ids.join(',') : location.pathname); }
  function km(a, b) { var R = 6371, r = Math.PI / 180, dl = (b.lat - a.lat) * r, dg = (b.lng - a.lng) * r;
    var h = Math.sin(dl / 2) * Math.sin(dl / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dg / 2) * Math.sin(dg / 2); return 2 * R * Math.asin(Math.sqrt(h)); }
  function rows() {
    var L = [['Rating', function (s) { return '<b>' + s.rt.toFixed(1) + '</b> out of 10'; }],
      ['Rank in B.C.', function (s) { return '#' + s.r.toLocaleString() + ' of ' + S.length.toLocaleString(); }],
      ['Students tested', function (s) { return s.p == null ? 'About ' + s.ex : Math.round(s.ex * s.p / 100); }],
      ['Grades', function (s) { return (X[s.id] || [])[0] || 'Ask the school'; }],
      ['School size', function (s) { var n = (X[s.id] || [])[1]; return n ? n.toLocaleString() + ' students' : 'Not published'; }],
      ['Type', function (s) { return s.t === 'I' ? 'Independent' : 'Public'; }],
      ['Programs', function (s) { var p = (X[s.id] || [])[2] || []; return p.length ? esc(p.join(', ')) : 'Ask the school'; }],
      ['Before and after school care', function (s) { return (X[s.id] || [])[3] || 'Ask the school'; }]];
    if (me) L.push(['Distance from you', function (s) { return s.lat == null ? 'Not mapped' : km(me, s).toFixed(1) + ' km'; }]);
    return L;
  }
  function render() {
    var list = ids.map(function (id) { return byId[id]; }).filter(Boolean);
    $('cmpCount').textContent = list.length ? list.length + ' of 3 schools' : 'Pick 2 or 3 schools to compare.';
    if (!list.length) { $('cmpGrid').innerHTML = ''; return; }
    var cols = 'style="--n:' + list.length + '"';
    var h = '<div class="cg-row cg-head" ' + cols + '>' + list.map(function (s) {
      return '<div class="cg-cell"><a href="/schools/' + s.slug + '/">' + esc(s.n) + '</a><span class="sr-sub">' + esc(s.c) + '</span>' +
        '<button type="button" class="cg-x" data-rm="' + s.id + '" aria-label="Remove ' + esc(s.n) + '">Remove</button></div>'; }).join('') + '</div>';
    rows().forEach(function (r) {
      h += '<p class="cg-lab">' + r[0] + '</p><div class="cg-row" ' + cols + '>' + list.map(function (s) { return '<div class="cg-cell">' + r[1](s) + '</div>'; }).join('') + '</div>';
    });
    $('cmpGrid').innerHTML = h;
  }
  function add(id) {
    if (!byId[id] || ids.indexOf(id) > -1) return;
    if (ids.length >= 3) { $('cmpMsg').textContent = 'You can compare up to 3 schools. Remove one to add another.'; return; }
    ids.push(id); $('cmpMsg').textContent = ''; save(); render();
  }
  $('cmpGrid').addEventListener('click', function (e) { var id = e.target.getAttribute && e.target.getAttribute('data-rm'); if (!id) return; ids.splice(ids.indexOf(id), 1); save(); render(); });
  var Q = $('cmpQ'), R = $('cmpRes');
  Q.addEventListener('input', function () {
    var q = Q.value.trim().toLowerCase();
    if (q.length < 2) { R.innerHTML = ''; return; }
    R.innerHTML = S.filter(function (s) { return s.n.toLowerCase().indexOf(q) > -1; }).slice(0, 8).map(function (s) {
      return '<li><button type="button" data-add="' + s.id + '">' + esc(s.n) + ' <span class="sr-sub">' + esc(s.c) + '</span></button></li>'; }).join('') || '<li class="sr-sub">No school by that name.</li>';
  });
  R.addEventListener('click', function (e) { var b = e.target.closest('[data-add]'); if (!b) return; add(b.getAttribute('data-add')); Q.value = ''; R.innerHTML = ''; Q.focus(); });
  $('cmpNear').onclick = function () {
    if (!navigator.geolocation) return;
    $('cmpNear').textContent = 'Finding you...';
    navigator.geolocation.getCurrentPosition(function (p) { me = {lat: p.coords.latitude, lng: p.coords.longitude}; $('cmpNear').hidden = true; render(); },
      function () { $('cmpNear').textContent = 'Location not available'; }, {timeout: 10000});
  };
  Promise.all([fetch(window.SR_DATA).then(function (r) { return r.json(); }), fetch(window.SR_EXTRA).then(function (r) { return r.json(); })]).then(function (d) {
    S = d[0].schools; X = d[1]; S.forEach(function (s) { byId[s.id] = s; });
    var p = new URLSearchParams(location.search), stored = [];
    try { stored = JSON.parse(localStorage.getItem('nba-cmp') || '[]') || []; } catch (e) {}
    ids = (p.get('ids') ? p.get('ids').split(',') : stored).filter(function (id) { return byId[id]; }).slice(0, 3);
    if (p.get('add')) add(p.get('add'));
    save(); render();
  }).catch(function () { $('cmpCount').textContent = 'The school list couldn\'t load. Please refresh the page.'; });
})();
