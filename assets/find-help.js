/* Find help: search, profiles, sign-in, caregiver profile editor, messages and admin.
   Claude, Dec 22, 2026. Talks to Supabase (see _supabase/schema.sql). Settings in /assets/find-help-config.js.
   Add ?demo=1 to /find-help/ or /find-help/profile/?id=demo1 to preview with made-up profiles while it isn't set up. */
(function () {
  'use strict';
  var PAGE = (document.currentScript && document.currentScript.dataset.page) || '';
  var CFG = window.FH_CONFIG || {};
  var READY = !!(CFG.url && CFG.key && window.supabase);
  var DEMO = !READY && /[?&]demo=1\b|id=demo/.test(location.search);
  var sb = READY ? window.supabase.createClient(CFG.url, CFG.key, { auth: { persistSession: true, autoRefreshToken: true } }) : null;
  var $ = function (id) { return document.getElementById(id); };
  var KIND = { babysitter: 'Babysitter', nanny: 'Nanny', cleaner: 'House cleaner' };
  var KIND_PL = { babysitter: 'babysitters', nanny: 'nannies', cleaner: 'house cleaners' };
  var AGE = { infant: 'Babies', toddler: 'Toddlers', preschool: 'Preschool', school: 'School age' };
  var EXTRA = { drives: 'Drives', pickup: 'School pickup', cooking: 'Cooks meals', pets: 'OK with pets', special_needs: 'Special needs experience',
    overnight: 'Overnights', tutoring: 'Homework help', deep_clean: 'Deep cleans', laundry: 'Laundry', eco_products: 'Eco cleaning products' };
  var AVG = { babysitter: 24, nanny: 26, cleaner: 28 };   // Vancouver averages, Dec 2026 (Nanny Lane, Babysits, Sitly, Expatistan)
  var DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun'], SLOTS = [['am', 'Mornings'], ['pm', 'Afternoons'], ['eve', 'Evenings']];
  var MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function say(el, text, err) { if (!el) return; el.textContent = text || ''; el.classList.toggle('err', !!err); }
  function photo(path) { return !path ? '' : (/^https?:/.test(path) ? path : CFG.url + '/storage/v1/object/public/photos/' + path); }
  function month(d) { if (!d) return ''; var p = String(d).split('-'); return MONTHS[+p[1] - 1] + ' ' + p[0]; }
  function active(ts) {
    var h = (Date.now() - new Date(ts).getTime()) / 36e5;
    if (h < 24) return ['Active today', ''];
    if (h < 24 * 7) return ['Active this week', ''];
    return ['Active this month', 'away'];
  }
  function name(c) { return c.first_name + (c.last_initial ? ' ' + c.last_initial + '.' : ''); }
  function friendly(e) {
    var m = (e && (e.message || e.error_description)) || String(e || '');
    if (/rate limit|too many/i.test(m)) return 'Too many tries. Please wait a minute and try again.';
    if (/token has expired|invalid/i.test(m) && /otp|token/i.test(m)) return 'That code didn\'t work or has expired. Ask for a new one.';
    if (/fetch|network/i.test(m)) return 'We couldn\'t reach the server. Check your connection and try again.';
    return m.replace(/^.*?ERROR:\s*/, '');
  }
  function go(q) { return q.then(function () {}, function () {}); }   // query builders only run when awaited
  function soon() { var s = $('fhSoon'); if (s && !READY && !DEMO) s.hidden = false; }

  // ---------- made-up profiles for previews only (?demo=1) ----------
  var DEMO_ROWS = [
    { id: 'demo1', first_name: 'Priya', last_initial: 'S', kinds: ['babysitter', 'nanny'], area: 'Kitsilano, Vancouver', rate: 24, years: 6,
      about: 'I\'m an early childhood education student and have looked after kids for six years, from newborns to 10-year-olds. I love crafts, park days and bedtime stories, and I\'m happy to do school pickup.',
      ages: ['infant', 'toddler', 'preschool', 'school'], languages: ['English', 'Hindi', 'Punjabi'], extras: ['pickup', 'cooking'],
      availability: { mon: ['pm', 'eve'], tue: ['pm'], wed: ['pm', 'eve'], thu: ['pm'], fri: ['pm', 'eve'], sat: ['am', 'pm', 'eve'], sun: ['am'] },
      police_seen: '2026-11-15', first_aid_seen: '2026-10-02', last_active: new Date().toISOString(), km: 0.8, approved_at: '2026-12-03' },
    { id: 'demo2', first_name: 'Maya', last_initial: 'L', kinds: ['babysitter'], area: 'Arbutus Ridge, Vancouver', rate: 22, years: 3,
      about: 'University student who grew up with four younger cousins. Calm, reliable and always on time.', ages: ['toddler', 'preschool', 'school'],
      languages: ['English', 'Mandarin'], extras: ['drives'], availability: { fri: ['eve'], sat: ['pm', 'eve'], sun: ['pm'] },
      police_seen: null, first_aid_seen: '2026-09-20', last_active: new Date(Date.now() - 3 * 864e5).toISOString(), km: 1.4, approved_at: '2026-12-05' },
    { id: 'demo3', first_name: 'Grace', last_initial: 'T', kinds: ['babysitter', 'nanny'], area: 'Point Grey, Vancouver', rate: 26, years: 9,
      about: 'Mom of two grown kids and a nanny for nine years. Infants are my favourite.', ages: ['infant', 'toddler'], languages: ['English', 'Tagalog'],
      extras: ['cooking', 'laundry'], availability: { mon: ['am', 'pm'], tue: ['am', 'pm'], wed: ['am', 'pm'], thu: ['am', 'pm'] },
      police_seen: '2026-10-08', first_aid_seen: '2026-08-11', last_active: new Date().toISOString(), km: 2.1, approved_at: '2026-12-01' }
  ];

  // ---------- B.C. address lookup (the same free government geocoder the school and daycare finders use) ----------
  function geocode(text) {
    var q = /\b(BC|B\.C\.|British Columbia)\b/i.test(text) ? text : text + ', BC';
    return fetch('https://geocoder.api.gov.bc.ca/addresses.json?maxResults=1&minScore=50&addressString=' + encodeURIComponent(q))
      .then(function (r) { return r.json(); }).then(function (g) {
        var f = g.features && g.features[0];
        if (!f || f.properties.score < 50 || f.properties.matchPrecision === 'PROVINCE') throw new Error('We couldn\'t find that in B.C. Try a street address or a corner, like "W 4th Ave and Yew St, Vancouver".');
        return { lat: f.geometry.coordinates[1], lng: f.geometry.coordinates[0], city: f.properties.localityName || '' };
      });
  }

  // ---------- sign-in (email + 6-digit code, with Cloudflare's bot check if set up) ----------
  var captchaToken = null;
  function loadCaptcha() {
    if (!CFG.turnstile || !$('fhCaptcha') || $('fhCaptcha').dataset.done) return;
    $('fhCaptcha').dataset.done = '1';
    window.fhTurnstile = function () {
      window.turnstile.render('#fhCaptcha', { sitekey: CFG.turnstile, callback: function (t) { captchaToken = t; }, 'expired-callback': function () { captchaToken = null; } });
    };
    var s = document.createElement('script');
    s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=fhTurnstile'; s.async = true;
    document.head.appendChild(s);
  }
  function needSignIn(done) {
    sb.auth.getSession().then(function (r) {
      if (r.data.session) { done(r.data.session); return; }
      var box = $('fhSignin'); if (!box) return;
      box.hidden = false; loadCaptcha();
      var email = '';
      $('fhEmailForm').onsubmit = function (e) {
        e.preventDefault(); email = $('fhEmail').value.trim();
        if (CFG.turnstile && !captchaToken) { say($('fhSigninMsg'), 'Please finish the "I\'m human" check first.', true); return; }
        say($('fhSigninMsg'), 'Sending…');
        sb.auth.signInWithOtp({ email: email, options: { shouldCreateUser: true, captchaToken: captchaToken || undefined } }).then(function (res) {
          if (res.error) { say($('fhSigninMsg'), friendly(res.error), true); if (window.turnstile) window.turnstile.reset('#fhCaptcha'); captchaToken = null; return; }
          $('fhEmailForm').hidden = true; $('fhCodeForm').hidden = false; $('fhCode').focus();
          say($('fhSigninMsg'), 'We sent a code to ' + email + '. It can take a minute; check your spam folder too.');
        });
      };
      $('fhCodeForm').onsubmit = function (e) {
        e.preventDefault(); say($('fhSigninMsg'), 'Checking…');
        sb.auth.verifyOtp({ email: email, token: $('fhCode').value.trim(), type: 'email' }).then(function (res) {
          if (res.error) { say($('fhSigninMsg'), friendly(res.error), true); return; }
          box.hidden = true; say($('fhSigninMsg'), ''); done(res.data.session);
        });
      };
      $('fhRestart').onclick = function () { $('fhCodeForm').hidden = true; $('fhEmailForm').hidden = false; say($('fhSigninMsg'), ''); };
    });
  }

  // ---------- cards ----------
  function badges(c) {
    var b = [];
    if (c.police_seen) b.push('Police check seen ' + month(c.police_seen));
    if (c.first_aid_seen) b.push('First aid');
    if (c.years) b.push(c.years + (c.years === 1 ? ' yr' : ' yrs') + ' experience');
    return b.map(function (t) { return '<span class="fh-badge">' + esc(t) + '</span>'; }).join('');
  }
  function pic(c) {
    var p = photo(c.photo_path);
    return p ? '<img src="' + esc(p) + '" alt="' + esc(c.first_name) + '" loading="lazy">' : '<span class="fh-initial" aria-hidden="true">' + esc(c.first_name.charAt(0)) + '</span>';
  }
  function card(c, kind) {
    var a = active(c.last_active), avg = AVG[kind] || 25;
    var langs = (c.languages || []).slice(0, 3).join(', ');
    return '<a class="fh-card" href="/find-help/profile/?id=' + encodeURIComponent(c.id) + '&k=' + kind + '">' +
      '<div class="fh-pic">' + pic(c) + '<span class="fh-active ' + a[1] + '">' + a[0] + '</span></div>' +
      '<div class="fh-body"><div class="fh-top"><span class="fh-name">' + esc(name(c)) + '</span><span class="fh-rate">$' + c.rate + '<small>/hr</small></span></div>' +
      '<div class="fh-sub"><span>' + esc(c.area) + ' · ' + (c.km < 1 ? 'under 1 km' : c.km + ' km') + '</span><span>Vancouver avg $' + avg + '</span></div>' +
      '<div class="fh-badges">' + badges(c) + '</div>' + (langs ? '<div class="fh-small">' + esc(langs) + '</div>' : '') +
      '<span class="fh-cta">See ' + esc(c.first_name) + '\'s profile</span></div></a>';
  }

  // ---------- search page ----------
  function hub() {
    soon();
    var form = $('fhSearch'), here = null, page = 0, last = [];
    if (!READY && !DEMO) { Array.prototype.forEach.call(form.querySelectorAll('input,button,select'), function (x) { x.disabled = true; }); return; }
    var rate = $('fhRate');
    rate.oninput = function () { $('fhRateOut').textContent = rate.value >= 60 ? 'any rate' : '$' + rate.value + ' an hour'; };
    function kind() { return form.querySelector('input[name=kind]:checked').value; }
    function vals(n) { return Array.prototype.map.call(form.querySelectorAll('input[name=' + n + ']:checked'), function (x) { return x.value; }); }
    function run(more) {
      if (!here) return;
      if (!more) { page = 0; last = []; }
      var k = kind(), ages = vals('age'), extras = vals('extra');
      say($('fhMsg'), 'Looking…');
      var p = DEMO ? Promise.resolve({ data: DEMO_ROWS.filter(function (r) { return r.kinds.indexOf(k) >= 0; }).map(function (r, i, a) { return Object.assign({ total: a.length }, r); }) })
        : sb.rpc('search_caregivers', { lat: here.lat, lng: here.lng, kind: k, max_km: +$('fhKm').value, lim: 10, off: page * 10,
          max_rate: rate.value >= 60 ? null : +rate.value, need_police: $('fhPolice').checked, need_first_aid: $('fhFirstAid').checked,
          need_ages: ages.length ? ages : null, need_extras: extras.length ? extras : null });
      p.then(function (res) {
        if (res.error) { say($('fhMsg'), friendly(res.error), true); return; }
        say($('fhMsg'), '');
        last = last.concat(res.data || []);
        var total = last.length ? last[0].total : 0, out = $('fhResults');
        try { sessionStorage.setItem('fhBack', location.pathname + '?k=' + k); } catch (e) {}
        if (!last.length) {
          out.innerHTML = '<div class="fh-empty"><h2 class="fh-results-h">No ' + KIND_PL[k] + ' near you yet</h2>' +
            '<p>Find help is new, and profiles are added every day. Try a wider distance in More filters, or check back soon.</p>' +
            '<p>Know a great ' + KIND[k].toLowerCase() + '? Send them <a href="/find-help/join/">this page</a>: it\'s free for them too.</p></div>';
          $('fhNext').hidden = true; return;
        }
        out.innerHTML = '<h2 class="fh-results-h">' + total + ' ' + (total === 1 ? KIND[k].toLowerCase() : KIND_PL[k]) + ' near you</h2>' +
          '<p class="fh-small">Nearest and most recently active first. Every profile was checked by a person.</p>' +
          '<div class="fh-cards">' + last.map(function (c) { return card(c, k); }).join('') + '</div>';
        $('fhNext').hidden = last.length >= total;
        if (!more) out.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
      });
    }
    form.onsubmit = function (e) {
      e.preventDefault();
      var v = $('fhWhere').value.trim();
      if (!v) { say($('fhMsg'), 'Type your address or a nearby corner, like "2550 W 10th Ave, Vancouver".', true); return; }
      if (DEMO) { here = { lat: 49.26, lng: -123.16 }; run(); return; }
      say($('fhMsg'), 'Finding you…');
      geocode(v).then(function (g) { here = g; run(); }).catch(function (err) { say($('fhMsg'), err.message || 'Address search isn\'t working right now. Try "Use my location".', true); });
    };
    $('fhNear').onclick = function () {
      if (!navigator.geolocation) { say($('fhMsg'), 'Your browser can\'t share your location. Type an address instead.', true); return; }
      say($('fhMsg'), 'Finding you…');
      navigator.geolocation.getCurrentPosition(function (p) { here = { lat: p.coords.latitude, lng: p.coords.longitude }; run(); },
        function () { say($('fhMsg'), 'We couldn\'t get your location. Type an address instead.', true); }, { maximumAge: 600000, timeout: 10000 });
    };
    Array.prototype.forEach.call(form.querySelectorAll('input[name=kind], #fhMore input, #fhMore select'), function (x) { x.addEventListener('change', function () { if (here) run(); }); });
    $('fhNext').onclick = function () { page++; run(true); };
    var k0 = new URLSearchParams(location.search).get('k');
    if (k0 && KIND[k0]) form.querySelector('input[value=' + k0 + ']').checked = true;
  }

  // ---------- profile page ----------
  function profilePage() {
    soon();
    var q = new URLSearchParams(location.search), id = q.get('id'), k = q.get('k') || '';
    try { var back = sessionStorage.getItem('fhBack'); if (back) $('fhBack').href = back; } catch (e) {}
    if (!id || (!READY && !DEMO)) { $('fhProfile').innerHTML = READY ? '<p>This profile isn\'t available.</p>' : ''; return; }
    var p = DEMO ? Promise.resolve({ data: DEMO_ROWS.filter(function (r) { return r.id === id; })[0] })
      : sb.from('caregivers').select('id,first_name,last_initial,kinds,area,rate,about,ages,languages,years,extras,availability,photo_path,status,police_seen,first_aid_seen,approved_at,last_active').eq('id', id).maybeSingle();
    p.then(function (res) {
      var c = res.data;
      if (!c) { $('fhProfile').innerHTML = '<p>This profile isn\'t available any more. The caregiver may have paused it.</p><p><a class="btn" href="/find-help/">Search again</a></p>'; return; }
      document.title = name(c) + ', ' + c.kinds.map(function (x) { return KIND[x]; }).join(' and ') + ' in ' + c.area + ' | Nurtured by Aanchal';
      var kk = KIND[k] && c.kinds.indexOf(k) >= 0 ? k : c.kinds[0], a = active(c.last_active);
      var av = '<div class="fh-avail" role="table" aria-label="When ' + esc(c.first_name) + ' is usually free"><span></span>' + DAYS.map(function (d) { return '<span>' + d.charAt(0).toUpperCase() + '</span>'; }).join('');
      SLOTS.forEach(function (s) {
        av += '<span>' + s[1] + '</span>' + DAYS.map(function (d) {
          var on = (c.availability[d] || []).indexOf(s[0]) >= 0;
          return '<i class="' + (on ? 'on' : '') + '" title="' + d + ' ' + s[1].toLowerCase() + (on ? ': usually free' : ': not usually free') + '"></i>';
        }).join('');
      });
      av += '</div>';
      var checked = [];
      if (c.police_seen) checked.push('<li><strong>Police check seen, ' + month(c.police_seen) + '.</strong> A person looked at it and noted the month. We don\'t keep the file.</li>');
      if (c.first_aid_seen) checked.push('<li><strong>First aid certificate seen, ' + month(c.first_aid_seen) + '.</strong></li>');
      checked.push('<li><strong>Profile approved by a person</strong>' + (c.approved_at ? ' on ' + new Date(c.approved_at).toLocaleDateString('en-CA', { month: 'long', day: 'numeric', year: 'numeric' }) : '') + '.</li>');
      var facts = [['Offers', c.kinds.map(function (x) { return KIND[x]; }).join(', ')], ['Experience', c.years + (c.years === 1 ? ' year' : ' years')]];
      if (c.ages.length) facts.push(['Ages', c.ages.map(function (x) { return AGE[x]; }).join(', ')]);
      if (c.languages.length) facts.push(['Languages', c.languages.join(', ')]);
      if (c.extras.length) facts.push(['Also', c.extras.map(function (x) { return EXTRA[x]; }).join(', ')]);
      $('fhProfile').innerHTML = '<article class="fh-prof"><div class="fh-prof-pic">' + pic(c) + '</div>' +
        '<div class="fh-top"><h1>' + esc(name(c)) + '</h1><span class="fh-rate">$' + c.rate + '<small>/hr</small></span></div>' +
        '<div class="fh-sub"><span>' + esc(KIND[kk]) + ' · ' + esc(c.area) + '</span><span>Vancouver avg $' + AVG[kk] + '</span></div>' +
        '<p class="fh-small"><span class="fh-active ' + a[1] + '" style="position:static">' + a[0] + '</span></p>' +
        '<div class="fh-badges">' + badges(c) + '</div>' +
        '<p><a class="btn" href="#fhContact">Message ' + esc(c.first_name) + '</a></p>' +
        '<div class="fh-box"><h2>What we checked</h2><ul>' + checked.join('') + '</ul>' +
        '<h2 style="margin-top:14px">What we didn\'t check</h2><p class="fh-small">Identity, references, past families or the right to work in Canada. Ask for these yourself, call the references, and look at any police check in person. <a href="/find-help/safety/">Safety tips</a></p></div>' +
        (c.about ? '<h2>About ' + esc(c.first_name) + '</h2><p style="white-space:pre-line">' + esc(c.about) + '</p>' : '') +
        '<h2>When ' + esc(c.first_name) + '\'s usually free</h2>' + av +
        '<div class="fh-facts" style="margin-top:18px">' + facts.map(function (f) { return '<div><small>' + f[0] + '</small>' + esc(f[1]) + '</div>'; }).join('') + '</div>' +
        (c.kinds.indexOf('nanny') >= 0 ? '<div class="fh-employer"><strong>Hiring ' + esc(c.first_name) + ' every week?</strong> A regular nanny is usually your employee. B.C. minimum wage is $18.25 an hour. <a href="/find-help/hiring-a-nanny-in-bc/">What you need to do</a></div>' : '') +
        '</article>';
      $('fhContact').hidden = false; $('fhContactH').textContent = 'Message ' + c.first_name; $('fhReport').hidden = false;
      if (DEMO) { $('fhContact').insertAdjacentHTML('beforeend', '<p class="fh-small">Preview only: messages work once Find help opens.</p>'); return; }
      $('fhContact').addEventListener('focusin', function once() {
        $('fhContact').removeEventListener('focusin', once);
      });
      needSignIn(function (session) {
        if (session.user.id === c.id) { say($('fhSendMsg'), 'This is your own profile.'); return; }
        $('fhSendForm').hidden = false;
        sb.from('people').select('display_name').eq('id', session.user.id).maybeSingle().then(function (r) {
          if (!r.data || !r.data.display_name) $('fhNameRow').hidden = false;
        });
        $('fhSendForm').onsubmit = function (e) {
          e.preventDefault(); say($('fhSendMsg'), 'Sending…');
          var nm = $('fhNameRow').hidden ? null : $('fhMyName').value.trim();
          var first = nm ? sb.from('people').update({ display_name: nm }).eq('id', session.user.id) : Promise.resolve({});
          first.then(function () { return sb.rpc('start_conversation', { caregiver: c.id, body: $('fhBody').value.trim() }); }).then(function (r) {
            if (r.error) { say($('fhSendMsg'), friendly(r.error), true); return; }
            $('fhSendForm').hidden = true;
            $('fhSendMsg').innerHTML = 'Sent. ' + esc(c.first_name) + ' gets an email to say there\'s a message. <a href="/find-help/inbox/?c=' + r.data + '">See the conversation</a>';
          });
        };
      });
      $('fhReportForm').onsubmit = function (e) {
        e.preventDefault();
        sb.auth.getSession().then(function (r) {
          if (!r.data.session) { say($('fhReportMsg'), 'Please sign in first, in the message box above. Or email aanchal@nurturedbyaanchal.com.', true); return; }
          sb.from('reports').insert({ reporter: r.data.session.user.id, caregiver_id: c.id, reason: $('fhReason').value, details: $('fhDetails').value.trim() })
            .then(function (x) { say($('fhReportMsg'), x.error ? friendly(x.error) : 'Thank you. A person will look at it within a day.', !!x.error); if (!x.error) $('fhReportForm').hidden = true; });
        });
      };
    });
  }

  // ---------- photo shrink: 800 px WebP (JPEG if the browser can't), about 100 to 200 KB ----------
  function shrink(file, max) {
    return new Promise(function (ok, bad) {
      var img = new Image(), url = URL.createObjectURL(file);
      img.onload = function () {
        var s = Math.min(1, max / Math.max(img.width, img.height)), cv = document.createElement('canvas');
        cv.width = Math.round(img.width * s); cv.height = Math.round(img.height * s);
        cv.getContext('2d').drawImage(img, 0, 0, cv.width, cv.height); URL.revokeObjectURL(url);
        cv.toBlob(function (b) {
          if (b && b.type === 'image/webp') return ok(b);
          cv.toBlob(function (j) { j ? ok(j) : bad(new Error('Couldn\'t read that photo.')); }, 'image/jpeg', 0.82);
        }, 'image/webp', 0.8);
      };
      img.onerror = function () { bad(new Error('That file isn\'t a photo we can read. Try a JPG or PNG.')); };
      img.src = url;
    });
  }

  // ---------- caregiver profile editor ----------
  function join() {
    soon();
    if (!READY) { if ($('fhSignin')) $('fhSignin').hidden = true; return; }
    needSignIn(function (session) {
      var me = session.user.id, form = $('fhJoinForm'), newPhoto = null, row = null;
      go(sb.rpc('touch'));
      sb.from('caregivers').select('id,first_name,last_initial,kinds,area,rate,about,ages,languages,years,extras,availability,photo_path,status,police_seen,first_aid_seen').eq('id', me).maybeSingle().then(function (r) {
        row = r.data; form.hidden = false; $('fhChecks').hidden = !row; $('fhManage').hidden = !row;
        if (row) {
          $('fhJoinH').textContent = 'Your profile';
          var st = { pending: 'A person is checking your profile. It shows to parents once it\'s approved, usually within 2 days.',
            approved: 'Your profile is live. Parents near you can find and message you.', paused: 'Your profile is paused, so parents can\'t see it.',
            removed: 'Your profile was removed. Email aanchal@nurturedbyaanchal.com if you think that\'s a mistake.' }[row.status];
          $('fhStatus').hidden = false; $('fhStatus').textContent = st;
          $('fhViewMine').href = '/find-help/profile/?id=' + me;
          $('fhPause').textContent = row.status === 'paused' ? 'Show my profile again' : 'Pause my profile';
          $('jSave').textContent = 'Save changes';
          $('jWhere').required = false; $('jWhere').placeholder = 'Only if you moved';
          $('jFirst').value = row.first_name; $('jInitial').value = row.last_initial; $('jArea').value = row.area; $('jRate').value = row.rate;
          $('jYears').value = row.years; $('jAbout').value = row.about; $('jLangs').value = row.languages.join(', ');
          [['kinds', row.kinds], ['ages', row.ages], ['extras', row.extras]].forEach(function (p) {
            Array.prototype.forEach.call(form.querySelectorAll('input[name=' + p[0] + ']'), function (x) { x.checked = p[1].indexOf(x.value) >= 0; });
          });
          Array.prototype.forEach.call(form.querySelectorAll('input[name=av]'), function (x) {
            var ds = x.value.split(':'); x.checked = (row.availability[ds[0]] || []).indexOf(ds[1]) >= 0;
          });
          if (row.photo_path) { $('jPhotoImg').src = photo(row.photo_path); $('jPhotoImg').hidden = false; }
          $('jAdult').checked = $('jOwn').checked = true;
        }
      });
      $('jPhoto').onchange = function () {
        var f = this.files[0]; if (!f) return;
        shrink(f, 800).then(function (b) { newPhoto = b; $('jPhotoImg').src = URL.createObjectURL(b); $('jPhotoImg').hidden = false; })
          .catch(function (err) { say($('fhJoinMsg'), err.message, true); });
      };
      $('jRate').oninput = function () { $('jRateNote').textContent = this.value && +this.value < 18.25 ? 'That\'s below B.C.\'s $18.25 minimum wage, which applies to regular nannies.' : 'B.C. minimum wage is $18.25 an hour (June 2026).'; };
      form.onsubmit = function (e) {
        e.preventDefault();
        var vals = function (n) { return Array.prototype.map.call(form.querySelectorAll('input[name=' + n + ']:checked'), function (x) { return x.value; }); };
        var kinds = vals('kinds');
        if (!kinds.length) { say($('fhJoinMsg'), 'Pick at least one: babysitter, nanny or house cleaner.', true); return; }
        if (!row && !newPhoto) { say($('fhJoinMsg'), 'Please add a photo of yourself. Profiles with a photo get far more messages.', true); return; }
        if (/\b\d{3}[\s.-]?\d{3}[\s.-]?\d{4}\b|@[a-z0-9-]+\./i.test($('jAbout').value)) { say($('fhJoinMsg'), 'Please take your phone number or email out of "About you". Parents message you here first.', true); return; }
        var av = {};
        vals('av').forEach(function (v) { var p = v.split(':'); (av[p[0]] = av[p[0]] || []).push(p[1]); });
        var data = { id: me, first_name: $('jFirst').value.trim(), last_initial: $('jInitial').value.trim().toUpperCase().slice(0, 1), kinds: kinds,
          area: $('jArea').value.trim(), rate: +$('jRate').value, years: +$('jYears').value || 0, about: $('jAbout').value.trim(),
          ages: vals('ages'), extras: vals('extras'), availability: av, note_to_admin: $('jNote').value.trim(),
          languages: $('jLangs').value.split(',').map(function (s) { return s.trim(); }).filter(Boolean).slice(0, 8) };
        say($('fhJoinMsg'), 'Saving…');
        var where = $('jWhere').value.trim();
        var loc = where ? geocode(where).then(function (g) { data.loc = 'SRID=4326;POINT(' + g.lng.toFixed(2) + ' ' + g.lat.toFixed(2) + ')'; }) : Promise.resolve();
        loc.then(function () {
          if (!newPhoto) return;
          var path = me + '/' + Date.now() + (newPhoto.type === 'image/webp' ? '.webp' : '.jpg');
          return sb.storage.from('photos').upload(path, newPhoto, { contentType: newPhoto.type, upsert: false }).then(function (u) {
            if (u.error) throw u.error;
            if (row && row.photo_path) go(sb.storage.from('photos').remove([row.photo_path]));
            data.photo_path = path;
          });
        }).then(function () {
          if (row) { delete data.id; return sb.from('caregivers').update(data).eq('id', me); }
          return sb.from('caregivers').insert(data);
        }).then(function (r) {
          if (r && r.error) throw r.error;
          go(sb.from('people').update({ display_name: data.first_name }).eq('id', me));
          say($('fhJoinMsg'), row ? 'Saved. If you changed your photo, name or "About you", a person checks it again before it shows.' : 'Thank you! A person will check your profile, usually within 2 days. You can add a police check or first aid badge below.');
          if (!row) { row = data; $('fhChecks').hidden = false; $('fhManage').hidden = false; $('fhViewMine').href = '/find-help/profile/?id=' + me; }
        }).catch(function (err) { say($('fhJoinMsg'), friendly(err), true); });
      };
      function upload(input, kind) {
        input.onchange = function () {
          var f = input.files[0]; if (!f) return;
          if (f.size > 5 * 1048576) { say($('fhCheckMsg'), 'That file is over 5 MB. Try a photo instead of a scan.', true); return; }
          say($('fhCheckMsg'), 'Uploading…');
          var path = me + '/' + kind + '-' + Date.now() + (f.type === 'application/pdf' ? '.pdf' : '.' + (f.type.split('/')[1] || 'jpg'));
          sb.storage.from('checks').upload(path, f, { contentType: f.type }).then(function (u) {
            if (u.error) throw u.error;
            return sb.from('check_uploads').insert({ caregiver_id: me, kind: kind, file_path: path });
          }).then(function (r) {
            if (r.error) throw r.error;
            say($('fhCheckMsg'), 'Got it. A person will look at it, add your badge and delete the file.');
          }).catch(function (err) { say($('fhCheckMsg'), friendly(err), true); });
        };
      }
      upload($('cPolice'), 'police'); upload($('cAid'), 'first_aid');
      $('fhPause').onclick = function () {
        var to = row.status === 'paused' ? 'approved' : 'paused';
        sb.from('caregivers').update({ status: to }).eq('id', me).then(function (r) {
          if (r.error) { say($('fhJoinMsg'), friendly(r.error), true); return; }
          location.reload();
        });
      };
      $('fhDelete').onclick = function () {
        if (!confirm('Delete your profile, photo, messages and account for good? This can\'t be undone.')) return;
        var rm = row && row.photo_path ? sb.storage.from('photos').remove([row.photo_path]) : Promise.resolve();
        rm.then(function () { return sb.rpc('delete_me'); }).then(function (r) {
          if (r.error) { say($('fhJoinMsg'), friendly(r.error), true); return; }
          sb.auth.signOut().then(function () { location.href = '/find-help/?deleted=1'; });
        });
      };
    });
  }

  // ---------- messages ----------
  function inbox() {
    soon();
    if (!READY) { if ($('fhSignin')) $('fhSignin').hidden = true; return; }
    needSignIn(function (session) {
      var me = session.user.id, open = null, chan = null, other = null;
      go(sb.rpc('touch'));
      function list() {
        $('fhThread').hidden = true; $('fhInbox').hidden = false;
        sb.rpc('my_inbox').then(function (r) {
          if (r.error) { $('fhInbox').textContent = friendly(r.error); return; }
          if (!r.data.length) { $('fhInbox').innerHTML = '<p>No messages yet. <a href="/find-help/">Find a sitter, nanny or cleaner</a>.</p>'; return; }
          $('fhInbox').innerHTML = r.data.map(function (c) {
            var av = c.other_photo ? '<img src="' + esc(photo(c.other_photo)) + '" alt="">' : '<span class="fh-av" aria-hidden="true">' + esc(c.other_name.charAt(0)) + '</span>';
            return '<button type="button" class="fh-inbox-row" data-c="' + c.id + '" data-o="' + c.other_id + '" data-n="' + esc(c.other_name) + '">' + av +
              '<span><strong>' + esc(c.other_name) + '</strong><small>' + esc(c.last_body || '') + '</small></span>' +
              (c.unread ? '<span class="fh-unread">' + c.unread + ' new</span>' : '') + '</button>';
          }).join('');
          Array.prototype.forEach.call($('fhInbox').querySelectorAll('.fh-inbox-row'), function (b) {
            b.onclick = function () { show(+b.dataset.c, b.dataset.o, b.dataset.n); };
          });
        });
      }
      function bubble(m) {
        var t = new Date(m.created_at).toLocaleString('en-CA', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
        return '<div class="fh-bubble' + (m.sender_id === me ? ' me' : '') + '">' + esc(m.body) + '<time>' + t + '</time></div>';
      }
      function show(cid, oid, nm) {
        open = cid; other = oid;
        $('fhInbox').hidden = true; $('fhThread').hidden = false; $('fhThreadH').textContent = nm; say($('fhThreadMsg'), '');
        history.replaceState(null, '', '?c=' + cid);
        sb.from('messages').select('id,sender_id,body,created_at,read_at').eq('conversation_id', cid).order('created_at').then(function (r) {
          $('fhMsgs').innerHTML = (r.data || []).map(bubble).join('');
          go(sb.from('messages').update({ read_at: new Date().toISOString() }).eq('conversation_id', cid).neq('sender_id', me).is('read_at', null));
        });
        if (chan) sb.removeChannel(chan);
        chan = sb.channel('c' + cid).on('postgres_changes', { event: 'INSERT', schema: 'public', table: 'messages', filter: 'conversation_id=eq.' + cid }, function (p) {
          if (p.new.sender_id !== me) { $('fhMsgs').insertAdjacentHTML('beforeend', bubble(p.new)); go(sb.from('messages').update({ read_at: new Date().toISOString() }).eq('id', p.new.id)); }
        }).subscribe();
      }
      $('fhReplyForm').onsubmit = function (e) {
        e.preventDefault(); var body = $('fhReply').value.trim(); if (!body || !open) return;
        sb.from('messages').insert({ conversation_id: open, sender_id: me, body: body }).select('id,sender_id,body,created_at').single().then(function (r) {
          if (r.error) { say($('fhThreadMsg'), friendly(r.error), true); return; }
          $('fhReply').value = ''; $('fhMsgs').insertAdjacentHTML('beforeend', bubble(r.data));
        });
      };
      $('fhThreadBack').onclick = function () { history.replaceState(null, '', location.pathname); if (chan) sb.removeChannel(chan); list(); };
      $('fhBlock').onclick = function () {
        if (!confirm('Block this person? Neither of you will be able to send more messages.')) return;
        sb.from('blocks').insert({ blocker: me, blocked: other }).then(function (r) { say($('fhThreadMsg'), r.error ? friendly(r.error) : 'Blocked.', !!r.error); });
      };
      $('fhReportMsgBtn').onclick = function () {
        var why = prompt('What happened? A person will read this conversation and your note.');
        if (why === null) return;
        sb.from('messages').select('id').eq('conversation_id', open).neq('sender_id', me).order('created_at', { ascending: false }).limit(1).then(function (r) {
          var mid = r.data && r.data[0] ? r.data[0].id : null;
          return sb.from('reports').insert({ reporter: me, message_id: mid, reason: 'other', details: why.slice(0, 1000) });
        }).then(function (x) { say($('fhThreadMsg'), x.error ? friendly(x.error) : 'Thank you. A person will look at it within a day.', !!x.error); });
      };
      var c0 = new URLSearchParams(location.search).get('c');
      if (c0) {
        sb.rpc('my_inbox').then(function (r) {
          var c = (r.data || []).filter(function (x) { return String(x.id) === c0; })[0];
          c ? show(c.id, c.other_id, c.other_name) : list();
        });
      } else list();
    });
  }

  // ---------- admin ----------
  function admin() {
    soon();
    if (!READY) { if ($('fhSignin')) $('fhSignin').hidden = true; return; }
    needSignIn(function (session) {
      var out = $('fhAdmin');
      sb.from('people').select('is_admin').eq('id', session.user.id).single().then(function (r) {
        if (!r.data || !r.data.is_admin) { out.innerHTML = '<p>This page is for Find help admins.</p>'; return; }
        load();
      });
      function load() {
        Promise.all([
          sb.rpc('admin_pending'),
          sb.from('check_uploads').select('id,caregiver_id,kind,file_path,created_at').eq('status', 'waiting').order('created_at'),
          sb.from('reports').select('id,caregiver_id,message_id,reason,details,created_at').eq('status', 'open').order('created_at')
        ]).then(function (r) {
          var p = r[0].data || [], ch = r[1].data || [], rp = r[2].data || [];
          out.innerHTML = '<h2>Profiles to check (' + p.length + ')</h2>' + (p.length ? p.map(function (c) {
            return '<div class="fh-admin-card"><img src="' + esc(photo(c.photo_path)) + '" alt="Photo of ' + esc(c.first_name) + '"><div>' +
              '<strong>' + esc(name(c)) + '</strong> · ' + esc(c.kinds.join(', ')) + ' · ' + esc(c.area) + ' · $' + c.rate + '/hr · ' + c.years + ' yrs<br>' +
              '<p style="white-space:pre-line">' + esc(c.about) + '</p>' + (c.note_to_admin ? '<p class="fh-small">Note to us: ' + esc(c.note_to_admin) + '</p>' : '') +
              '<p class="fh-small">Check: real face, no children in photo, no contact details or money requests, care for at most 2 other children at home.</p>' +
              '<button class="btn" data-a="approve" data-id="' + c.id + '">Approve</button><button class="btn btn-ghost-dark" data-a="remove" data-id="' + c.id + '">Remove</button></div></div>';
          }).join('') : '<p>None waiting.</p>') +
          '<h2>Documents to look at (' + ch.length + ')</h2>' + (ch.length ? ch.map(function (u) {
            return '<div class="fh-admin-card" style="grid-template-columns:1fr"><div><strong>' + (u.kind === 'police' ? 'Police check' : 'First aid') + '</strong> for <a href="/find-help/profile/?id=' + u.caregiver_id + '">this caregiver</a>. ' +
              '<button class="fh-link" data-a="view" data-path="' + esc(u.file_path) + '">Open the file</button><br>' +
              '<label>Date on the document <input type="date" id="d' + u.id + '"></label> ' +
              '<button class="btn" data-a="accept" data-id="' + u.id + '" data-c="' + u.caregiver_id + '" data-k="' + u.kind + '" data-path="' + esc(u.file_path) + '">Accept and delete file</button>' +
              '<button class="btn btn-ghost-dark" data-a="reject" data-id="' + u.id + '" data-path="' + esc(u.file_path) + '">Reject and delete file</button></div></div>';
          }).join('') : '<p>None waiting.</p>') +
          '<h2>Reports (' + rp.length + ')</h2>' + (rp.length ? rp.map(function (x) {
            return '<div class="fh-admin-card" style="grid-template-columns:1fr"><div><strong>' + esc(x.reason) + '</strong> · ' + new Date(x.created_at).toLocaleString('en-CA') +
              (x.caregiver_id ? ' · <a href="/find-help/profile/?id=' + x.caregiver_id + '">profile</a>' : '') + (x.message_id ? ' · message #' + x.message_id : '') +
              '<p>' + esc(x.details) + '</p>' + (x.caregiver_id ? '<button class="btn btn-ghost-dark" data-a="remove" data-id="' + x.caregiver_id + '">Remove profile</button>' : '') +
              '<button class="btn" data-a="close" data-id="' + x.id + '">Close report</button></div></div>';
          }).join('') : '<p>None open.</p>');
        });
      }
      out.onclick = function (e) {
        var b = e.target.closest('button[data-a]'); if (!b) return;
        var a = b.dataset.a, id = b.dataset.id, done = function (r) { if (r && r.error) alert(friendly(r.error)); load(); };
        if (a === 'approve') sb.rpc('admin_set', { caregiver: id, new_status: 'approved' }).then(done);
        if (a === 'remove' && confirm('Remove this profile?')) sb.rpc('admin_set', { caregiver: id, new_status: 'removed' }).then(done);
        if (a === 'close') sb.from('reports').update({ status: 'closed' }).eq('id', id).then(done);
        if (a === 'view') sb.storage.from('checks').createSignedUrl(b.dataset.path, 300).then(function (r) { if (r.data) window.open(r.data.signedUrl, '_blank', 'noopener'); });
        if (a === 'accept') {
          var d = $('d' + id).value; if (!d) { alert('Type the date on the document first.'); return; }
          var arg = { caregiver: b.dataset.c }; arg[b.dataset.k === 'police' ? 'police' : 'first_aid'] = d;
          sb.rpc('admin_set', arg).then(function (r) {
            if (r.error) return done(r);
            return sb.storage.from('checks').remove([b.dataset.path]).then(function () { return sb.from('check_uploads').update({ status: 'accepted' }).eq('id', id); }).then(done);
          });
        }
        if (a === 'reject') sb.storage.from('checks').remove([b.dataset.path]).then(function () { return sb.from('check_uploads').update({ status: 'rejected' }).eq('id', id); }).then(done);
      };
    });
  }

  ({ hub: hub, profile: profilePage, join: join, inbox: inbox, admin: admin }[PAGE] || function () {})();
  if (READY && /[?&]deleted=1/.test(location.search) && $('fhMsg')) say($('fhMsg'), 'Your account and profile are deleted.');
})();
