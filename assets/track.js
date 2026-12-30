/* Click tracking for the buttons that matter most (added Dec 21, 2026, at Anuj's request).
   Pushes one Tag Manager event per click: {event: 'cta_click', cta_name, cta_location, cta_detail, link_url}.
   Never sends anything a reader typed (no addresses, no search words) and no personal data.
   Tag Manager (GTM-WCXZNB4X) passes these on to Google Analytics as the "cta_click" event. */
/* Inside the installed app only: load the app's bottom bar and saved pages (Dec 30, 2026, see _tools/pwa.py).
   In a normal browser this does nothing. */
(function () {
  if (!(window.matchMedia && matchMedia('(display-mode: standalone)').matches) && navigator.standalone !== true) return;
  if (document.querySelector('script[src^="/assets/app/app.js"]')) return;
  var l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/assets/app/app.css'; document.head.appendChild(l);
  var s = document.createElement('script'); s.src = '/assets/app/app.js'; document.head.appendChild(s);
})();

(function () {
  var dl = window.dataLayer = window.dataLayer || [];

  function area(el) {
    if (el.closest('header, nav')) return 'header';
    if (el.closest('footer')) return 'footer';
    var s = el.closest('section[id], div[id], aside[id], form[id]');
    return s ? s.id : 'main';
  }
  function clean(u) {
    if (!u) return '';
    if (/^mailto:/i.test(u)) return 'mailto';
    return u.split('?')[0].split('#')[0];
  }
  function send(name, el, detail, url) {
    try {
      dl.push({ event: 'cta_click', cta_name: name, cta_location: area(el),
        cta_detail: detail || '', link_url: clean(url), page_path: location.pathname });
    } catch (e) {}
  }
  function txt(el) { return (el.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60); }
  function startHere(a) {
    var list = a.closest('ul, ol, div');
    var h = list && list.previousElementSibling;
    return !!(h && /^H[1-4]$/.test(h.tagName) && /start here/i.test(h.textContent));
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target;
    if (!t || !t.closest) return;

    // schools hub: which kind of result was picked, never what was typed
    var o = t.closest('#shHits li[data-i]');
    if (o) return send('school_result_pick', o, o.querySelector('.sh-tile') ? 'school' : 'place', '');

    var a = t.closest('a[href]');
    if (a) {
      if (a.dataset.city) return send('school_city_pick', a, a.dataset.city, '');
      if (a.dataset.compare) return send('school_compare', a, '', '');
      var h = a.getAttribute('href') || '';
      if (/instagram\.com/i.test(h)) {
        var reel = /\/(reel|p)\//i.test(h);
        return send(reel ? 'instagram_reel' : 'instagram_follow', a, txt(a), h);
      }
      if (/^mailto:/i.test(h)) {
        var m = /subject=([^&]*)/i.exec(h), subj = '';
        try { subj = m ? decodeURIComponent(m[1]) : ''; } catch (e) { subj = ''; }
        if (/subscribe|sunday brief|reminder/i.test(subj)) return send('email_signup', a, subj, h);
        if (/collab/i.test(subj)) return send('collab_email', a, subj, h);
        return send('email_aanchal', a, subj, h);
      }
      if (/\/work-with-me\/?$/.test(h)) return send('work_with_me', a, txt(a), h);
      if (/\/guides\/[^\/]+\.pdf$/i.test(h)) return send('free_guide_download', a, txt(a), h);
      if (/^\/schools\/?$/.test(h) && a.classList.contains('btn')) return send('find_my_schools', a, txt(a), h);
      if (startHere(a)) return send('start_here', a, txt(a), h);
      return;
    }

    var b = t.closest('button');
    if (!b) return;
    if (b.classList.contains('sh-near')) return send('school_near_me', b, '', '');
    if (b.id === 'srCmpGo') return send('school_compare', b, '', '');
    if (b.id === 'srMapBtn' || b.classList.contains('sr-mapload')) return send('school_map', b, txt(b), '');
    if (b.classList.contains('sr-chip') && b.dataset.f) return send('school_filter', b, b.dataset.f, '');
    if (b.classList.contains('chip') && b.dataset.f && document.getElementById('rQ')) return send('recipe_filter', b, b.dataset.f, '');
  }, true);

  document.addEventListener('submit', function (ev) {
    var f = ev.target;
    if (!f || !f.id) return;
    if (f.id === 'srAForm') return send('school_address_search', f, '', '');
    if (f.id === 'srForm') return send('school_name_search', f, '', '');
  }, true);

  document.addEventListener('change', function (ev) {
    var s = ev.target;
    if (!s || !s.id) return;
    if (s.id === 'srCity') return send('school_city_pick', s, s.value, '');
    if (s.id === 'wx-city') return send('weather_city_pick', s, s.value, '');
    if (s.matches('input[data-cmp]') && s.checked) return send('school_add_to_compare', s, '', '');
  }, true);
})();
