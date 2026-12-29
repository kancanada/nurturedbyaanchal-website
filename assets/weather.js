/* Weather strip on /news/ (Claude, Dec 21, 2026). Live data from Environment and Climate Change Canada's
   free City Page Weather service (api.weather.gc.ca, no key). If it can't load, the strip shows a link instead.
   Built by _tools/news_weather.py. See CLAUDE-CHANGES.md. */
(function () {
  var box = document.getElementById('wx');
  if (!box || !window.fetch) return;
  var API = 'https://api.weather.gc.ca/collections/citypageweather-realtime/items';
  var KEY = 'nab-wx-city', CACHE = 'nab-wx-v1:', TTL = 20 * 60 * 1000;
  var CITIES = [
    ['Metro Vancouver', [['Vancouver', 49.2827, -123.1207], ['Burnaby', 49.2488, -122.9805], ['Surrey', 49.1913, -122.849],
      ['Richmond', 49.1666, -123.1336], ['Coquitlam', 49.2838, -122.7932], ['North Vancouver', 49.32, -123.0724],
      ['West Vancouver', 49.3286, -123.1602], ['New Westminster', 49.2057, -122.911], ['Delta', 49.0847, -123.0587],
      ['Langley', 49.1044, -122.6604], ['Maple Ridge', 49.2194, -122.6019], ['White Rock', 49.0253, -122.8026]]],
    ['Fraser Valley and Sea to Sky', [['Abbotsford', 49.0504, -122.3045], ['Chilliwack', 49.1579, -121.9515],
      ['Squamish', 49.7016, -123.1558], ['Whistler', 50.1163, -122.9574]]],
    ['Vancouver Island', [['Victoria', 48.4284, -123.3656], ['Nanaimo', 49.1659, -123.9401], ['Courtenay', 49.6841, -124.9904],
      ['Campbell River', 50.0244, -125.2475]]],
    ['Interior and North', [['Kelowna', 49.888, -119.496], ['Kamloops', 50.6745, -120.3273], ['Vernon', 50.267, -119.272],
      ['Penticton', 49.4991, -119.5937], ['Nelson', 49.4928, -117.2948], ['Cranbrook', 49.5122, -115.7694],
      ['Prince George', 53.9171, -122.7497], ['Fort St. John', 56.2465, -120.8476], ['Terrace', 54.5182, -128.6032],
      ['Prince Rupert', 54.315, -130.3208]]]
  ];
  var ALL = {};
  CITIES.forEach(function (g) { g[1].forEach(function (c) { ALL[c[0]] = c; }); });

  /* The service's fields can come as plain values or as {en, fr} or {value: ...}. */
  function L(v) {
    if (v == null) return null;
    if (typeof v !== 'object') return v;
    if (Array.isArray(v)) return v.length ? L(v[0]) : null;
    if ('en' in v) return L(v.en);
    if ('value' in v) return L(v.value);
    return null;
  }
  function g(o, path) {
    return path.split('.').reduce(function (a, k) { return a == null ? null : a[k]; }, o);
  }
  function list(v) {
    if (!v) return [];
    if (Array.isArray(v)) return v;
    if (typeof v === 'object') {
      for (var k in v) if (Array.isArray(v[k])) return v[k];
      return Object.keys(v).length ? [v] : [];
    }
    return [];
  }
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; });
  }
  function safeUrl(u) {
    try { var x = new URL(u); if (x.protocol === 'https:' && /(^|\.)(weather\.gc\.ca|canada\.ca)$/.test(x.hostname)) return x.href; } catch (e) {}
    return null;
  }
  function deg(n) {
    var v = parseFloat(n);
    return isNaN(v) ? null : Math.round(v) + '\u00b0';
  }

  function pickFeature(fs, lat, lon) {
    var best = null, bd = 1e9;
    fs.forEach(function (f) {
      var c = g(f, 'geometry.coordinates');
      if (!c || c.length < 2) return;
      var d = Math.pow(c[1] - lat, 2) + Math.pow((c[0] - lon) * Math.cos(lat * Math.PI / 180), 2);
      if (d < bd) { bd = d; best = f; }
    });
    return best || fs[0] || null;
  }
  function load(city) {
    var c = ALL[city] || ALL.Vancouver;
    try {
      var hit = JSON.parse(localStorage.getItem(CACHE + c[0]) || 'null');
      if (hit && Date.now() - hit.t < TTL) return Promise.resolve(hit.f);
    } catch (e) {}
    function q(r) {
      var bbox = [(c[2] - r).toFixed(3), (c[1] - r).toFixed(3), (c[2] + r).toFixed(3), (c[1] + r).toFixed(3)].join(',');
      return fetch(API + '?f=json&lang=en&limit=20&bbox=' + bbox).then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      });
    }
    return q(0.3).then(function (d) {
      var fs = (d && d.features) || [];
      return fs.length ? fs : q(1.2).then(function (d2) { return (d2 && d2.features) || []; });
    }).then(function (fs) {
      var f = pickFeature(fs, c[1], c[2]);
      if (!f) throw new Error('no city page');
      try { localStorage.setItem(CACHE + c[0], JSON.stringify({t: Date.now(), f: f})); } catch (e) {}
      return f;
    });
  }

  function warnings(p) {
    var out = [];
    list(p.warnings).forEach(function (w) {
      var evs = list(w && (w.event || w.events));
      (evs.length ? evs : [w]).forEach(function (e) {
        if (!e) return;
        var type = String(L(e.type) || '').toLowerCase();
        if (/ended/.test(type)) return;
        var d = L(e.description) || L(e.name) || '';
        if (d) out.push({text: d, type: type, url: safeUrl(L(e.url) || L(w.url))});
      });
    });
    return out;
  }

  function render(f, city) {
    var p = f.properties || {};
    var where = L(p.name) || city;
    var link = safeUrl(L(p.url)) || 'https://weather.gc.ca/';
    var cc = p.currentConditions || {};
    var temp = deg(L(cc.temperature));
    var cond = L(cc.condition) || '';
    var ws = warnings(p);
    if (!temp && !cond) throw new Error('no data');
    /* One line since Dec 29, 2026: city, temperature, sky, then any warning. The link is the source. */
    var names = ws.map(function (w) { return w.text; }).filter(function (t, i, a) { return a.indexOf(t) === i; });
    box.innerHTML = picker(city) + ' <a href="' + esc(link) + '" rel="noopener" title="Environment and Climate Change Canada: ' + esc(where) + '">' +
      esc([temp, cond ? cond.toLowerCase() : ''].filter(Boolean).join(', ')) + '<span class="sr-vh">, forecast from Environment Canada</span></a>.' +
      (names.length ? ' <a class="wx-alert" href="' + esc(ws[0].url || link) + '" rel="noopener">' + esc(tidy(names[0])) + '</a>' + (names.length > 1 ? ' and ' + (names.length - 1) + ' more' : '') : '');
    box.hidden = false;
    wire();
  }
  /* "YELLOW WARNING - COASTAL FLOODING" reads as "Yellow warning: coastal flooding" */
  function tidy(t) {
    if (t === t.toUpperCase()) t = t.charAt(0) + t.slice(1).toLowerCase();
    return t.replace(/\s+-\s+/, ': ');
  }
  function picker(city) {
    return '<label><span class="sr-vh">Weather for</span><select id="wx-city">' + CITIES.map(function (grp) {
      return '<optgroup label="' + esc(grp[0]) + '">' + grp[1].map(function (c) {
        return '<option' + (c[0] === city ? ' selected' : '') + '>' + esc(c[0]) + '</option>';
      }).join('') + '</optgroup>';
    }).join('') + '</select></label>';
  }
  function fail(city) {
    box.innerHTML = picker(city) + ' <a href="https://weather.gc.ca/" rel="noopener">See the forecast</a>.';
    box.hidden = false;
    wire();
  }
  function wire() {
    var s = document.getElementById('wx-city');
    if (s) s.addEventListener('change', function () {
      try { localStorage.setItem(KEY, s.value); } catch (e) {}
      box.classList.add('wx-busy');
      show(s.value);
    });
  }
  function show(city) {
    load(city).then(function (f) { render(f, city); }).catch(function () { fail(city); }).then(function () { box.classList.remove('wx-busy'); });
  }
  var start = 'Vancouver';
  try { var saved = localStorage.getItem(KEY); if (saved && ALL[saved]) start = saved; } catch (e) {}
  show(start);
})();
