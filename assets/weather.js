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

  /* Icons: simple line drawings, no emoji. */
  var P = {
    sun: '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>',
    moon: '<path d="M19.5 14.6A7.8 7.8 0 0 1 9.4 4.5a7.8 7.8 0 1 0 10.1 10.1z"/>',
    part: '<path d="M8.5 4.3v1.6M3.6 9.2h1.6M5 5.7l1.1 1.1M12 5.7l-1.1 1.1"/><path d="M5.8 11.4a3.2 3.2 0 0 1 5.9-2.1"/><path d="M8 19.5h9.5a3.6 3.6 0 0 0 .4-7.2 5 5 0 0 0-9.6 1.2A3 3 0 0 0 8 19.5z"/>',
    cloud: '<path d="M7 18.5h10.5a4 4 0 0 0 .4-8 5.6 5.6 0 0 0-10.8 1.4A3.3 3.3 0 0 0 7 18.5z"/>',
    rain: '<path d="M7 14.5h10.5a4 4 0 0 0 .4-8 5.6 5.6 0 0 0-10.8 1.4A3.3 3.3 0 0 0 7 14.5z"/><path d="M8.5 17.5l-1 2.5M12.5 17.5l-1 2.5M16.5 17.5l-1 2.5"/>',
    snow: '<path d="M7 14h10.5a4 4 0 0 0 .4-8 5.6 5.6 0 0 0-10.8 1.4A3.3 3.3 0 0 0 7 14z"/><path d="M8 17.5v.01M12 17.5v.01M16 17.5v.01M10 20.5v.01M14 20.5v.01" stroke-width="2.4"/>',
    storm: '<path d="M7 14h10.5a4 4 0 0 0 .4-8 5.6 5.6 0 0 0-10.8 1.4A3.3 3.3 0 0 0 7 14z"/><path d="M12.5 15l-2 3.5h3l-2 3.5"/>',
    fog: '<path d="M7 12.5h10.5a4 4 0 0 0 .4-8 5.6 5.6 0 0 0-10.8 1.4A3.3 3.3 0 0 0 7 12.5z"/><path d="M4 16h16M6 19.5h12"/>',
    wind: '<path d="M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7"/>',
    alert: '<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5M12 17.2v.01"/>'
  };
  function svg(k) {
    return '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (P[k] || P.cloud) + '</svg>';
  }
  function kind(text, code, night) {
    var t = (text || '').toLowerCase();
    if (/thunder|lightning/.test(t)) return 'storm';
    if (/snow|flurr|ice pellet|blizzard/.test(t)) return 'snow';
    if (/rain|shower|drizzle/.test(t)) return 'rain';
    if (/fog|mist|haze|smoke/.test(t)) return 'fog';
    if (/wind/.test(t) && !/cloud|sun|clear/.test(t)) return 'wind';
    if (/partly|mainly sunny|mainly clear|mix of sun|a few clouds|increasing|clearing/.test(t)) return 'part';
    if (/sunny|clear/.test(t)) return night ? 'moon' : 'sun';
    if (/cloud|overcast/.test(t)) return 'cloud';
    var c = parseInt(code, 10);
    if (isNaN(c)) return 'cloud';
    if (c === 0 || c === 1) return 'sun';
    if (c === 30 || c === 31) return 'moon';
    if (c === 2 || c === 4 || c === 5 || c === 32) return 'part';
    if ([9, 19, 39, 46, 47].indexOf(c) > -1) return 'storm';
    if ([7, 8, 15, 16, 17, 18, 25, 26, 27, 37, 38, 40].indexOf(c) > -1) return 'snow';
    if ([6, 11, 12, 13, 14, 28, 36].indexOf(c) > -1) return 'rain';
    if ([23, 24, 44, 45].indexOf(c) > -1) return 'fog';
    if (c === 43) return 'wind';
    return 'cloud';
  }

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

  function forecastLine(f) {
    var name = L(g(f, 'period.textForecastName')) || L(f.period) || '';
    var text = L(g(f, 'abbreviatedForecast.textSummary')) || '';
    var code = L(g(f, 'abbreviatedForecast.icon')) || L(g(f, 'abbreviatedForecast.iconCode'));
    var temps = list(g(f, 'temperatures.temperature') || g(f, 'temperatures'));
    var tv = null, cls = '';
    temps.forEach(function (t) {
      if (tv != null) return;
      var v = L(t.value != null ? t.value : t);
      if (v != null && !isNaN(parseFloat(v))) { tv = v; cls = (L(t['class']) || '').toLowerCase(); }
    });
    var night = /night|tonight/i.test(name);
    if (!cls) cls = night ? 'low' : 'high';
    if (!name && !text) return '';
    return '<li><span class="wx-ic wx-ic-s">' + svg(kind(text, code, night)) + '</span><span><b>' + esc(name) + '</b> ' + esc(text) +
      (tv != null ? ' <span class="wx-hl">' + (cls === 'low' ? 'Low ' : 'High ') + deg(tv) + '</span>' : '') + '</span></li>';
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
    var code = L(cc.iconCode);
    var hr = new Date().getHours(), night = hr < 6 || hr >= 18;
    var fcs = list(g(p, 'forecastGroup.forecasts') || g(p, 'forecastGroup.forecast')).slice(0, 2).map(forecastLine).join('');
    var ws = warnings(p);
    if (!temp && !fcs) throw new Error('no data');
    var alert = ws.length ? '<p class="wx-alert' + (/warning/.test(ws[0].type) || /warning/i.test(ws[0].text) ? ' wx-red' : '') + '">' + svg('alert') +
      '<span><b>' + esc(ws.map(function (w) { return w.text; }).filter(function (t, i, a) { return a.indexOf(t) === i; }).join(' · ')) + '</b> for ' + esc(where) + '. ' +
      '<a href="' + esc(ws[0].url || link) + '" rel="noopener">What it means</a></span></p>' : '';
    box.innerHTML = alert +
      '<div class="wx-row">' +
      '<div class="wx-now">' + (temp ? '<span class="wx-ic">' + svg(kind(cond, code, night)) + '</span><span class="wx-t">' + temp + '</span>' : '') +
      '<span class="wx-c">' + esc(cond || 'Forecast') + '<small>' + (where !== city ? esc(city) + ' · forecast for ' + esc(where) : 'Now in ' + esc(where)) + '</small></span></div>' +
      (fcs ? '<ul class="wx-fc">' + fcs + '</ul>' : '') +
      picker(city) + '</div>' +
      '<p class="wx-src">Source: <a href="' + esc(link) + '" rel="noopener">Environment and Climate Change Canada</a></p>';
    box.hidden = false;
    wire();
  }
  function picker(city) {
    return '<label class="wx-pick"><span class="sr-vh">Weather for</span><select id="wx-city">' + CITIES.map(function (grp) {
      return '<optgroup label="' + esc(grp[0]) + '">' + grp[1].map(function (c) {
        return '<option' + (c[0] === city ? ' selected' : '') + '>' + esc(c[0]) + '</option>';
      }).join('') + '</optgroup>';
    }).join('') + '</select></label>';
  }
  function fail(city) {
    box.innerHTML = '<p class="wx-fail">' + svg('cloud') + '<span>Weather for ' + esc(city) + ' didn\u2019t load. ' +
      '<a href="https://weather.gc.ca/" rel="noopener">See the forecast on weather.gc.ca</a></span>' + picker(city) + '</p>';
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
