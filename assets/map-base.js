/* The street map under every pin: OpenFreeMap vector tiles (free, commercial use allowed, no key) in the site's own colours
   (/data/map-style.json). If a browser can't draw it, or the tiles don't answer, it falls back to the plain OpenStreetMap tiles.
   Use: NBA_BASE(leafletMap, onFail). Added December 29, 2026. */
(function () {
  var ML = 'https://cdnjs.cloudflare.com/ajax/libs/maplibre-gl/4.7.1/maplibre-gl.min', PL = 'https://cdn.jsdelivr.net/npm/@maplibre/maplibre-gl-leaflet@0.0.22/leaflet-maplibre-gl.js';
  function js(u, ok, bad) { var s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = bad; document.head.appendChild(s); }
  function webgl() { try { var c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; } }
  window.NBA_BASE = function (map, onFail, onReady) {
    var done = false;
    function plain() {
      if (done) return; done = true; var good = 0, bad = 0;
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 19, attribution: '&copy; OpenStreetMap contributors'})
        .on('tileload', function () { good++; }).on('tileerror', function () { if (++bad > 3 && !good && onFail) onFail(); }).addTo(map);
    }
    function vector() {
      if (done) return;
      try {
        var layer = L.maplibreGL({style: '/data/map-style.json', attribution: '<a href="https://openfreemap.org">OpenFreeMap</a> &copy; <a href="https://www.openmaptiles.org/">OpenMapTiles</a> Data from <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
        var gl = layer.getMaplibreMap(), t = setTimeout(swap, 9000);
        map.nbaGl = gl;
        function swap() { if (done) return; clearTimeout(t); map.nbaGl = null; map.removeLayer(layer); plain(); }
        if (onReady) gl.once('styledata', onReady);
        gl.on('sourcedata', function (e) { if (e.tile && !done) { done = true; clearTimeout(t); } });
      } catch (e) { plain(); }
    }
    if (!webgl()) { plain(); return; }
    if (window.maplibregl && L.maplibreGL) { vector(); return; }
    var c = document.createElement('link'); c.rel = 'stylesheet'; c.href = ML + '.css'; document.head.appendChild(c);
    js(ML + '.js', function () { js(PL, vector, plain); }, plain);
  };
})();
