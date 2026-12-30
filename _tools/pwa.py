"""The installable app: manifest, service worker, /app/ page, saved pages and alerts (Claude, Dec 30, 2026, at Anuj's request).
See CLAUDE-CHANGES.md. build.py calls build() last. Sources: this file, _tools/pwa_src/ and assets/app/ (app.css and the icons).

STAGE decides who sees it. Change only this word:
  "off"   nothing. /sw.js then removes the app's saved pages from any phone that had it.
  "test"  /app/ exists but nothing links to it and search engines are told to skip it. All other pages stay the same.
  "live"  every page offers the app to phones, /app/ is in the footer and the sitemap, and the privacy page explains it.
"""
import hashlib, html, json, os, re
from datetime import datetime, timedelta, timezone

STAGE = "test"

# The page the app opens on. If the news page becomes the home page, change this to "/" and the first tab below with it.
# Phones that already have the app pick the change up by themselves, because APP_ID stays the same. Never change APP_ID.
START = "/news/"
APP_ID = "/?app=nurtured"
NAME, SHORT = "Nurtured by Aanchal", "Nurtured"

# Address of the alerts service (a Supabase function: see _supabase/push/README.md). Empty = alerts not set up yet:
# in "test" the button shows a sample alert on that phone only, and in "live" the alerts part stays hidden.
ALERTS_API = ""

TABS = [   # the bar at the bottom of the app: name, address, icon (24 px strokes)
    ("News", START, '<path d="M4 5h13v14H6a2 2 0 01-2-2z"/><path d="M17 9h3v8a2 2 0 01-2 2M7.5 9h6M7.5 12.5h6M7.5 16h4"/>'),
    ("Schools", "/schools/", '<path d="M3 10l9-5 9 5-9 5-9-5z"/><path d="M7 12.5V17c0 1.2 2.2 2.5 5 2.5s5-1.3 5-2.5v-4.5"/>'),
    ("Daycares", "/childcare/", '<path d="M4 11l8-6.5 8 6.5"/><path d="M6 9.5V20h12V9.5"/><path d="M12 17.5s-3-1.8-3-3.7a1.5 1.5 0 013-.5 1.5 1.5 0 013 .5c0 1.9-3 3.7-3 3.7z"/>'),
    ("Recipes", "/recipes/", '<path d="M4 11h16a8 8 0 01-16 0z"/><path d="M9 7.5c0-1.5 1.5-1.5 1.5-3M13.5 7.5c0-1.5 1.5-1.5 1.5-3"/>'),
    ("Alerts", "/app/", '<path d="M6 16.5V11a6 6 0 0112 0v5.5l1.5 1.5h-15z"/><path d="M10 20.5a2 2 0 004 0"/>'),
]

# Alert topics parents choose from: id, name, one line, and the news topics (NEWS_TOPICS in build.py) each one covers.
TOPICS = [
    ("recalls", "Recalls", "Baby, kids' and food recalls to check at home", ("Recalls",)),
    ("schools", "Schools and child care", "Registration dates, closures and rule changes", ("Schools and child care",)),
    ("money", "Money and leave", "Benefit payments, fees and parental leave", ("Money and benefits", "Work and leave")),
    ("outings", "Things to do", "Outings and free days with the kids", ("Things to do",)),
    ("health", "Health and safety", "Vaccines, storms and warnings", ("Health and safety",)),
]
TOPIC_ID = {t: i for i, _, _, ts in TOPICS for t in ts}
TITLE_MAX, BODY_MAX = 48, 120          # longer text is cut off on a locked phone
ALERT_HOURS = 14                       # an alert that couldn't go out within this many hours is dropped, not sent late
URGENT_TOPICS = ("recalls", "schools", "health")

HERE = os.path.dirname(os.path.abspath(__file__))
_src = lambda n: open(os.path.join(HERE, "pwa_src", n), encoding="utf-8").read()
_hash = lambda b: hashlib.md5(b).hexdigest()[:8]
esc = html.escape


def head_extra():
    """Tags for every page's <head>. Empty until the app is live, so ordinary pages don't change during the test."""
    return _head_tags() if STAGE == "live" else ""


def _head_tags():
    return ('<link rel="manifest" href="/app.webmanifest">\n<meta name="mobile-web-app-capable" content="yes">\n'
            f'<meta name="apple-mobile-web-app-title" content="{SHORT}">\n')


def footer_link():
    return '      <p><a href="/app/">Get the app</a></p>\n' if STAGE == "live" else ""


def privacy_html():
    """The privacy page's section about the app and alerts. Must stay true: change it whenever what we keep changes."""
    if STAGE != "live":
        return ""
    t = ("<h2>The app and alerts</h2><p>If you add this site to your phone as an app, it saves recent pages on your phone so you can read them with no signal. "
         "Removing the app removes them.</p>")
    if ALERTS_API:
        t += ("<p>If you turn on alerts, we keep four things: the address your phone's browser gives us for sending alerts, the key that locks each alert so only your phone can read it, "
              "the topics you picked, and the dates you signed up, last used the app and last got an alert. We don't ask for your name, email, phone number or location. "
              "The list is stored in Canada with a company called Supabase. Each alert reaches your phone through Apple, Google, Mozilla or Microsoft, depending on your browser. "
              "Turn alerts off on the <a href=\"/app/\">app page</a> and your phone comes off the list right away. If a phone goes unused for a year, we delete it.</p>")
    return t


def problems(news):
    """Alert text a writer added to a story ("notify"), checked by check_site.py."""
    out = []
    for n in news:
        a = n.get("notify")
        if a is None:
            continue
        s = n.get("slug", "?")
        if not isinstance(a, dict) or set(a) - {"title", "body", "urgent"}:
            out.append(f"news story {s}: 'notify' takes only title, body and urgent")
            continue
        for k, m in (("title", TITLE_MAX), ("body", BODY_MAX)):
            v = a.get(k) or ""
            if not v.strip() or len(v) > m:
                out.append(f"news story {s}: notify {k} must be 1 to {m} characters (it has {len(v)})")
        if re.search(r"https?://|www\.|<", (a.get("title") or "") + (a.get("body") or "")):
            out.append(f"news story {s}: notify text can't hold a link or code")
        if n.get("topic") not in TOPIC_ID:
            out.append(f"news story {s}: a story with 'notify' needs a 'topic'")
        elif a.get("urgent") and TOPIC_ID[n["topic"]] not in URGENT_TOPICS:
            out.append(f"news story {s}: only recalls, schools and health alerts can be urgent")
        if not n.get("published"):
            out.append(f"news story {s}: a story with 'notify' needs a 'published' time")
    return out


ICON_SHARE = '<svg class="app-i" viewBox="0 0 24 24" role="img" aria-label="Share"><path d="M12 15V3.5M8 7l4-3.8L16 7"/><path d="M8 10H5.5v10.5h13V10H16"/></svg>'
ICON_MENU = '<svg class="app-i" viewBox="0 0 24 24" role="img" aria-label="page menu"><path d="M4 7h16M4 12h16M4 17h10"/></svg>'
ICON_DOTS = '<svg class="app-i" viewBox="0 0 24 24" role="img" aria-label="three dots"><path d="M12 5.5v.01M12 12v.01M12 18.5v.01" stroke-width="3.4"/></svg>'


def _app_page():
    topics = "".join(f'<label class="app-topic"><input type="checkbox" name="topic" value="{i}"><span><strong>{esc(n)}</strong><small>{esc(d)}</small></span></label>' for i, n, d, _ in TOPICS)
    test = '<p class="app-test">Test page. Alerts here only show a sample on this phone.</p>' if STAGE == "test" and not ALERTS_API else ""
    alerts = f"""
<section class="app-sec" id="alerts"><div class="wrap">
  <h2>Alerts</h2>
  <p>Pick what you want to hear about. You'll get one alert a day at most and four a week. An urgent recall or closure can come on top of that.</p>
  {test}
  <form id="alertForm">
    <fieldset><legend class="sr-only">Topics</legend>{topics}</fieldset>
    <p class="app-btns"><button class="btn" id="alertOn" type="submit" disabled>Turn on alerts</button> <button class="app-off" id="alertOff" type="button" hidden>Turn off all alerts</button></p>
    <p class="app-msg" id="alertMsg" role="status"></p>
    <p class="app-fine">We keep the topics you pick and a code that lets us reach this phone. No name, email or phone number. <a href="/privacy/">Privacy policy</a></p>
  </form>
  <p id="alertIos" hidden>On iPhone and iPad, alerts work once the app is on your Home Screen. Add it with the steps above, open it from the new icon, then tap <strong>Alerts</strong>.</p>
  <p id="alertBlocked" hidden>Alerts from this site are blocked on this phone. Allow notifications for {SHORT} in your phone's settings, then come back here.</p>
  <p id="alertCant" hidden>This browser can't show alerts. Open this page in Chrome, Edge, Firefox or Samsung Internet on Android, or in Safari on iPhone.</p>
</div></section>""" if (ALERTS_API or STAGE == "test") else ""
    return f"""<div class="app-top"><div class="wrap">
  <img src="/assets/app/icon-192.png" width="96" height="96" alt="">
  <div><h1>Nurtured by Aanchal on your phone</h1>
  <p>News for B.C. parents, school ratings, daycares and recipes, one tap from your home screen. It's free, and there's no app store.</p></div>
</div></div>
<section class="app-sec" id="appInstall"><div class="wrap">
  <h2>Add it to your phone</h2>
  <p><button class="btn" id="installBtn" type="button" hidden>Install the app</button></p>
  <p id="installDone" hidden><strong>Installed.</strong> Look for the olive "a" on your home screen.</p>
  <div id="stepsIos" hidden><h3>iPhone and iPad</h3><ol class="app-steps">
    <li>Open this page in <strong>Safari</strong>.</li>
    <li>Tap {ICON_SHARE} <strong>Share</strong>. If you don't see it, tap {ICON_MENU} first.</li>
    <li>Scroll down and tap <strong>Add to Home Screen</strong>.</li>
    <li>Leave <strong>Open as Web App</strong> on, if you see it, and tap <strong>Add</strong>.</li></ol></div>
  <div id="stepsAndroid" hidden><h3>Android</h3><ol class="app-steps">
    <li>Open this page in <strong>Chrome</strong>.</li>
    <li>Tap {ICON_DOTS} at the top right.</li>
    <li>Tap <strong>Add to Home screen</strong> or <strong>Install and create shortcut</strong>, then <strong>Install</strong>.</li></ol></div>
  <div id="stepsOther" hidden><h3>First, open this page in your browser</h3><p>You're inside another app, which can't install it. Open the menu at the top right, choose to open the page in your browser, and the steps will show there.</p></div>
  <div id="stepsDesk" hidden><h3>On a computer</h3><p>In Chrome or Edge, use the install icon in the address bar. On a Mac, use File, then Add to Dock in Safari. For your phone, open <strong>nurturedbyaanchal.com/app</strong> there.</p></div>
  <noscript><p>On iPhone, open this page in Safari, tap Share, then Add to Home Screen. On Android, open it in Chrome, tap the three dots, then Add to Home screen.</p></noscript>
</div></section>{alerts}
<section class="app-sec app-know"><div class="wrap">
  <h2>Good to know</h2>
  <ul>
    <li><strong>No signal?</strong> The newest stories and the last pages you opened are saved on your phone, marked with the time they were saved.</li>
    <li><strong>Always current.</strong> With a signal, you get the same live pages as the website.</li>
    <li><strong>To remove it,</strong> delete the icon like any other app.</li>
  </ul>
</div></section>
"""


def _offline_page():
    return """<div class="app-top"><div class="wrap"><img src="/assets/app/icon-192.png" width="96" height="96" alt="">
  <div><h1>No signal right now</h1><p>This page isn't saved on your phone, but these are.</p></div></div></div>
<section class="app-sec"><div class="wrap">
  <p><button class="btn" id="retry" type="button">Try again</button></p>
  <h2>Saved on this phone</h2>
  <p id="savedNone">Nothing yet. Open a few pages while you have a signal and they'll be here next time.</p>
  <ul class="app-savedlist" id="savedList"></ul>
  <h2>Numbers that work without data</h2>
  <p>These are phone calls, so they need a phone signal but no internet.</p>
  <ul class="app-calls">
    <li><a href="tel:911"><strong>9-1-1</strong><span>Emergency</span></a></li>
    <li><a href="tel:811"><strong>8-1-1</strong><span>HealthLink BC: a nurse, day or night</span></a></li>
    <li><a href="tel:18005678911"><strong>1-800-567-8911</strong><span>B.C. poison control</span></a></li>
  </ul>
</div></section>
"""


def _put(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    if not (os.path.exists(path) and open(path, encoding="utf-8").read() == text):
        open(path, "w", encoding="utf-8").write(text)


def build(write, head, header, footer, news, iso, topic_of):
    """Writes everything the app needs. news = the stories, newest first."""
    if STAGE == "off":
        _put("sw.js", _src("sw_off.js"))
        for f in ("app.webmanifest", "data/app.json", "data/notify.json", "assets/app/app.js", "app/index.html", "app/offline/index.html"):
            if os.path.exists(f):
                os.remove(f)
        return
    api = json.dumps(ALERTS_API)
    tabs = [{"name": n, "url": u, "icon": i} for n, u, i in TABS]
    app_js = (_src("app.js").replace("__TABS__", json.dumps(tabs)).replace("__API__", api).replace("__TEST__", "true" if STAGE == "test" else "false")
              .replace("__RECHECK__", str(15 * 60 * 1000)))
    _put("assets/app/app.js", app_js)
    css = open("assets/app/app.css", "rb").read()
    jsv, cssv = _hash(app_js.encode()), _hash(css)

    # pages
    robots = '<meta name="robots" content="noindex">'
    tags = f'<link rel="stylesheet" href="/assets/app/app.css?v={cssv}">\n' + ("" if STAGE == "live" else _head_tags())
    script = f'<script src="/assets/app/app.js?v={jsv}" defer></script>\n'
    hidden = lambda h: re.sub(r'<meta name="robots"[^>]*>', robots, h)
    noads = lambda h: re.sub(r'<script async src="https://pagead2[^\n]*\n', "", h)
    h = noads(head("Get the app", "Add Nurtured by Aanchal to your phone: B.C. parent news, school ratings, daycares and recipes, readable with no signal, with alerts you choose.", "/app/", tags))
    write("/app/", (hidden(h) if STAGE == "test" else h) + header("/app/") + _app_page() + footer(script))
    off = hidden(noads(head("No signal", "Pages saved on your phone, for when there's no signal.", "/app/offline/", tags)))
    write("/app/offline/", off + header("/app/offline/") + _offline_page() + footer(script))

    # manifest
    cut = [{"name": n, "url": u + "?from=shortcut", "icons": [{"src": "/assets/app/icon-192.png", "sizes": "192x192", "type": "image/png"}]}
           for n, u in (("Find a school", "/schools/"), ("Find a daycare", "/childcare/"), ("Doctors and clinics", "/doctors/"), ("Recalls", "/news/recalls/"))]
    man = {"id": APP_ID, "name": NAME, "short_name": SHORT, "description": "News for B.C. parents, school ratings, daycares and recipes.",
           "lang": "en-CA", "dir": "ltr", "start_url": START, "scope": "/", "display": "standalone",
           "background_color": "#FFFFFF", "theme_color": "#666640", "categories": ["news", "parenting", "education"],
           "icons": [{"src": f"/assets/app/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png", "purpose": "any"} for s in (192, 512)]
                    + [{"src": f"/assets/app/maskable-{s}.png", "sizes": f"{s}x{s}", "type": "image/png", "purpose": "maskable"} for s in (192, 512)],
           "shortcuts": cut}
    _put("app.webmanifest", json.dumps(man, ensure_ascii=False, indent=1) + "\n")

    # what the app saves for reading with no signal, and how it knows there is something new
    top = news[:10]
    v = max((iso(n, "updated") for n in top), default="")
    _put("data/app.json", json.dumps({"v": v, "save": list(dict.fromkeys([START, "/", "/news/key-dates/", "/news/recalls/"])),
                                      "stories": [{"url": f'/news/{n["slug"]}/', "title": n["title"]} for n in top]}, ensure_ascii=False, indent=1) + "\n")

    # alerts waiting to go out: the alerts service reads this file every few minutes
    now, items = datetime.now(timezone.utc), []
    for n in news:
        a = n.get("notify")
        if a and n.get("published") and now - datetime.fromisoformat(iso(n)) <= timedelta(hours=48):
            items.append({"slug": n["slug"], "topic": TOPIC_ID.get(topic_of(n), "health"), "title": a["title"], "body": a["body"],
                          "url": f'/news/{n["slug"]}/', "urgent": bool(a.get("urgent")), "published": iso(n)})
    _put("data/notify.json", json.dumps({"items": items}, ensure_ascii=False, indent=1) + "\n")

    # service worker: its version changes only when a file it keeps changes, so daily news doesn't touch it
    page = open("app/offline/index.html", encoding="utf-8").read()
    shell = ["/app/offline/"] + sorted(set(re.findall(r'(?:href|src)="(/(?:assets)/[^"]+)"', page))) + ["/assets/app/badge-96.png"]
    sw = _src("sw.js").replace("__SHELL__", json.dumps(shell)).replace("__API__", api)
    ver = _hash((sw + re.sub(r"© \d{4}", "", page)).encode())
    _put("sw.js", sw.replace("__VER__", ver))
