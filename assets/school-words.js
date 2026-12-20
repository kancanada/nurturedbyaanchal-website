/* Plain rating words for schools, shared by the search tool and the compare page.
   The cut-offs and wording live in _tools/school_rules.py (BANDS) and reach this file as window.SR_WORDS. */
(function () {
  var W = window.SR_WORDS; if (!W) return;
  function band(g) { for (var i = 0; i < W.bands.length; i++) if (g >= W.bands[i][0]) return W.bands[i]; return W.bands[W.bands.length - 1]; }
  function avg(a) { a = a.filter(function (v) { return v != null; }); return a.length ? a.reduce(function (x, y) { return x + y; }, 0) / a.length : null; }
  function gap(s, prov, k) { return s.cl && s.cl[k] != null ? s.cl[k] - prov[k] : null; }
  var SRW = {
    few: function (s) { return s.ex < W.small; },
    key: function (s) { return SRW.few(s) ? 'few' : band(s.s)[1]; },
    chip: function (s) { return W.chip[SRW.key(s)]; },
    label: function (s) { return SRW.few(s) ? W.few : band(s.s)[2]; },
    // reading = Grade 4 and 7 literacy, math = Grade 4 and 7 numeracy, latest year, each against the B.C. average
    subj: function (s, prov) {
      var r = avg([gap(s, prov, 'L4'), gap(s, prov, 'L7')]), m = avg([gap(s, prov, 'N4'), gap(s, prov, 'N7')]);
      return {r: r == null ? null : band(r), m: m == null ? null : band(m), rg: r, mg: m};
    },
    // "Above B.C. average in math, about average in reading"
    reason: function (s, prov) {
      if (SRW.few(s)) return W.few;
      var x = SRW.subj(s, prov);
      if (!x.r || !x.m) return band(s.s)[2] + ' overall';
      if (x.r[1] === x.m[1]) return x.r[2] + ' in reading and math';
      var mBest = x.mg >= x.rg;
      return mBest ? x.m[2] + ' in math, ' + x.r[3] + ' in reading' : x.r[2] + ' in reading, ' + x.m[3] + ' in math';
    },
    // "Students here score above the B.C. average in math and about average in reading."
    sentence: function (s, prov, when) {
      var w = when ? 'In the ' + when + ' tests, students here scored ' : 'Students here score ';
      if (SRW.few(s)) return 'Too few students wrote the provincial tests here to compare this school fairly.';
      var x = SRW.subj(s, prov);
      if (!x.r || !x.m) return w + band(s.s)[4] + ' on the provincial tests.';
      if (x.r[1] === x.m[1]) return w + x.r[4] + ' in reading and math.';
      return x.mg >= x.rg ? w + x.m[4] + ' in math and ' + x.r[3] + ' in reading.'
                          : w + x.r[4] + ' in reading and ' + x.m[3] + ' in math.';
    },
    trend: function (s, years) {
      var v = years.map(function (y) { return s.tr ? s.tr[y] : null; });
      if (SRW.few(s) || v.some(function (x) { return x == null; })) return null;
      var d = (v[3] + v[4]) / 2 - (v[0] + v[1]) / 2;
      return d >= W.trend ? 'Improving' : d <= -W.trend ? 'Slipping lately' : 'Steady';
    },
    low: function (s) { return s.p != null && s.p < W.low; },
    testWords: function (v, p) { return band(v - p)[3]; },
    bandOf: band
  };
  window.SRW = SRW;
})();
