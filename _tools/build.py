"""Builds the Nurtured by Aanchal static site.

Run from the repo root:  python3 _tools/build.py
Content (recipes, posts, shop picks) lives in _tools/content.py.
Photos: drop them in /images with the names in PHOTOS below and rebuild; until then a placeholder shows.
"""
import json, os, html, hashlib, re
from datetime import date

SITE = "https://nurturedbyaanchal.com"
EMAIL = "aanchal@nurturedbyaanchal.com"
IG = "https://www.instagram.com/nurturedbyaanchal/"
YT = "https://www.youtube.com/@NurturedByAanchal"
THREADS = "https://www.threads.net/@nurturedbyaanchal"
AVEE = "https://www.instagram.com/reel/DahF_vBMJ8L/"
SHORT = "1Y15WDU7Q_k"

PHOTOS = {"hero": "images/aanchal-hero.jpg", "about": "images/aanchal-kitchen.jpg",
          "family": "images/aanchal-family.jpg"}

# Google AdSense: put the publisher ID here (e.g. "ca-pub-1234567890123456") once Google approves the site.
# When set, the AdSense script goes on news and school ranking pages, and ads.txt is written.
ADSENSE = "ca-pub-9184005560609133"

# The finder tools: the "B.C. directories" list in the top menu (names there come from MENU below) and the row on the home page. Footer: FOOT below.
# To add a tool, add one line here: (name, address, one-line description, icon). Icons: school, calendar, home, doctor.
FIND = [
    ("School rankings", "/schools/", "Every B.C. school, rated in plain words", "school"),
    ("Kindergarten registration", "/schools/kindergarten-registration/", "Dates and how to register, by district", "calendar"),
    ("Daycares", "/childcare/", "Licensed daycares and $10 a day spots, on a map", "home"),
    ("Doctors and clinics", "/doctors/", "Walk-in clinics, and how to get a family doctor", "doctor"),   # Claude, Dec 22, 2026
]
# The top menu, Anuj's own structure (Jan 1, 2027): News, Entertainment, Things to do, For moms, B.C. directories.
# (name, address) is a plain link; (name, [(name, address), ...]) opens a list. Every address must be a real page with something on it.
# "Work with me", Brands and Contact are in the footer and on /about/. Which item lights up on a page: _menu_here().
NAV = [
    ("News", [("All news", "/"), ("Recalls", "/news/recalls/"), ("Money and benefits", "/news/money-and-benefits/"),
              ("Schools and child care", "/news/schools-and-child-care/"), ("Health and safety", "/news/health-and-safety/"),
              ("Work and leave", "/news/work-and-leave/")]),
    ("Entertainment", "/news/entertainment/"),
    ("Things to do", "/news/things-to-do/"),
    ("For moms", [("Recipes", "/recipes/"), ("Blog", "/blog/"), ("About me", "/about/")]),
    ("B.C. directories", [("Schools", "/schools/"), ("Kindergarten", "/schools/kindergarten-registration/"),
                          ("Daycares", "/childcare/"), ("Walk-in clinics", "/doctors/", "On a map, and how to get a family doctor")]),   # these show the icon and line from FIND, or their own line
]

try:
    from content import RECIPES, POSTS, SHOP
except ImportError:
    RECIPES, POSTS, SHOP = [], [], []
try:
    from drafts import DRAFT_POSTS
except ImportError:
    DRAFT_POSTS = []
POSTS = [p for p in POSTS if not p.get("draft")]
from photos import RECIPE_PHOTOS
from picks import PICKS, DISCLOSURE as PICKS_DISCLOSURE
for _r in RECIPES:
    if RECIPE_PHOTOS.get(_r["slug"]) and not _r.get("image"):
        _r["image"] = RECIPE_PHOTOS[_r["slug"]] + "?w=1200&h=900&fit=crop&crop=entropy&q=80&auto=format"
        _r["credit"] = 'Photo via <a href="https://unsplash.com/" rel="noopener">Unsplash</a>, <a href="https://unsplash.com/license" rel="noopener license">Unsplash License</a>'
from recipe_cards import make_all as _make_cards
_make_cards(RECIPES)

def absurl(u):
    return u if u.startswith("http") else SITE + u


# ---- article metadata shared by news, blog and picks ----
TZ = "-07:00"  # Vancouver: B.C. is on Pacific time (UTC-7) all year since Nov 1, 2026 (no more -08:00 in winter). See SITE-RULES.md
PUBLISHER = {"@type": "Organization", "name": "Nurtured by Aanchal", "url": SITE + "/",
             "logo": {"@type": "ImageObject", "url": SITE + "/favicon.png", "width": 192, "height": 192}}
AUTHOR = {"@type": "Person", "name": "Aanchal Bathija", "url": SITE + "/about/",
          "jobTitle": "Content creator and working mom", "sameAs": [IG, YT, THREADS]}

def _iso1(v):
    return v if "T" in v else f"{v}T06:00:00{TZ}"

def iso(item, key="published"):
    """Full ISO datetime. "published": its own field, else its date at 6 AM Vancouver.
    "updated": the real edit time when there is one, never earlier than the publish time; else the publish time."""
    pub = _iso1(item.get("published") or item.get("date"))
    if key != "updated":
        return pub
    upd = item.get("updated")
    if not upd:
        return pub
    upd = _iso1(upd)
    from datetime import datetime as _dt
    return upd if _dt.fromisoformat(upd) >= _dt.fromisoformat(pub) else pub

def article_meta(item, section):
    pub, mod = iso(item), iso(item, "updated")
    return (f'<meta property="og:type" content="article">\n<meta property="article:published_time" content="{pub}">\n'
            f'<meta property="article:modified_time" content="{mod}">\n<meta property="article:author" content="{SITE}/about/">\n'
            f'<meta property="article:section" content="{section}">\n')

def byline(item, read):
    pub, mod = iso(item), iso(item, "updated")
    upd = f' · Updated <time datetime="{mod}">{html.escape(item.get("updated_label", ""))}</time>' if item.get("updated") and item.get("updated_label") else ""
    return (f'<p class="meta-line">By <a href="/about/" rel="author">Aanchal Bathija</a> · '
            f'<time datetime="{pub}">{html.escape(item["date_label"])}</time>{upd} · {read}</p>')


def photo(key, alt):
    p = PHOTOS[key]
    if os.path.exists(p):
        return f'<div class="photo"><img src="/{p}" alt="{html.escape(alt)}"></div>'
    return '<div class="photo empty" role="img" aria-label="Photo of Aanchal"><span>AB</span></div>'


CSSV = hashlib.md5(open("assets/site.css","rb").read()).hexdigest()[:8]
CONV = hashlib.md5(open("assets/consent.js","rb").read()).hexdigest()[:8]   # cookie bar: the only file that loads Google, Instagram or YouTube
TRKV = hashlib.md5(open("assets/track.js","rb").read()).hexdigest()[:8]

def clean_desc(d, n=155):
    """Meta description that ends as a complete sentence (or clause) under about n characters, never with '...'."""
    d = " ".join(re.sub(r"<[^>]+>", "", d).split())
    if len(d) <= n:
        return d
    cut = d[:n]
    i = cut.rfind(". ")
    if i > n * 0.5:
        return cut[:i + 1]
    for sep in ("; ", ", ", " - ", ": "):
        i = cut.rfind(sep)
        if i > n * 0.55:
            return cut[:i].rstrip(",;:") + "."
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + "."


def _ads(path):
    """Pages that carry ad code once a reader accepts cookies. Until then they only name the AdSense account (a meta tag that loads nothing)."""
    return bool(ADSENSE) and (path == "/" or path.startswith(("/news/", "/schools/")))


def head(title, desc, path, extra=""):
    full = title if path == "/" else (f"{title} | Nurtured by Aanchal" if len(title) <= 42 else title)
    desc = clean_desc(desc)
    og_img = "" if "og:image" in extra else f'<meta property="og:image" content="{SITE}/images/aanchal-hero.jpg">\n'
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="p:domain_verify" content="e6897d2d2533594468cfc3d873342736">
<script defer src="/assets/consent.js?v={CONV}"{f' data-ads="{ADSENSE}"' if _ads(path) else ""}></script>
<script defer src="/assets/track.js?v={TRKV}"></script>
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
{"" if 'og:type' in extra else '<meta property="og:type" content="website">\n'}<meta property="og:site_name" content="Nurtured by Aanchal">
<meta property="og:locale" content="en_CA">
{og_img}<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#666640">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/poppins-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
{f'<meta name="google-adsense-account" content="{ADSENSE}">' + chr(10) if _ads(path) else ""}{extra}</head>
<body>
"""


_FIND_ICONS = {
    "school": '<path d="M3 10l9-5 9 5-9 5-9-5z"/><path d="M7 12.5V17c0 1.2 2.2 2.5 5 2.5s5-1.3 5-2.5v-4.5"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "home": '<path d="M4 11l8-6.5 8 6.5"/><path d="M6 9.5V20h12V9.5"/><path d="M12 17.5s-3-1.8-3-3.7a1.5 1.5 0 013-.5 1.5 1.5 0 013 .5c0 1.9-3 3.7-3 3.7z"/>',
    "doctor": '<path d="M6 3v6a4 4 0 008 0V3"/><path d="M10 13v2a5 5 0 0010 0v-2"/><circle cx="20" cy="11" r="2"/>',
}

# The lists in the top menu. Computers: point, click or press Enter; one list open at a time; Escape, a click outside or tabbing away closes it.
# Phones (menu open): tap a name to open or fold its list; the list for the section you're in starts open. Without JavaScript, keyboard focus opens them.
_NAV_JS = """<script>(function(){var d=document.documentElement;d.classList.add('js');var W=[].slice.call(document.querySelectorAll('.nav-drop'));if(!W.length)return;var mq=window.matchMedia('(max-width:900px)');
function btn(w){return w.querySelector('.nav-drop-btn')}function set(w,o){btn(w).setAttribute('aria-expanded',o?'true':'false')}function open(w){return btn(w).getAttribute('aria-expanded')==='true'}
function shut(x){W.forEach(function(w){if(w!==x)set(w,false)})}
function fit(){W.forEach(function(w){set(w,mq.matches&&w.classList.contains('is-here'))})}fit();if(mq.addEventListener)mq.addEventListener('change',fit);
W.forEach(function(w){var hov=false;
btn(w).addEventListener('click',function(){if(mq.matches)return set(w,!open(w));if(hov){hov=false;return set(w,true)}var o=!open(w);shut(w);set(w,o)});
w.addEventListener('pointerenter',function(e){if(mq.matches||e.pointerType!=='mouse')return;shut(w);hov=!open(w);set(w,true)});
w.addEventListener('pointerleave',function(e){if(mq.matches||e.pointerType!=='mouse')return;hov=false;set(w,false)});
w.addEventListener('focusout',function(e){if(!mq.matches&&e.relatedTarget&&!w.contains(e.relatedTarget))set(w,false)})});
document.addEventListener('keydown',function(e){if(e.key!=='Escape')return;if(mq.matches){var t=document.querySelector('.nav-toggle');if(document.body.classList.contains('nav-open')){t.click();t.focus()}return}
W.forEach(function(w){if(open(w)){var f=w.contains(document.activeElement);set(w,false);if(f)btn(w).focus()}})});
document.addEventListener('click',function(e){if(!mq.matches&&!W.some(function(w){return w.contains(e.target)}))shut()})})();</script>"""


def _menu_here(path):
    """(menu name, address of the item to light up or None) for a page's real address; (None, None) for pages outside the menu."""
    path = "/" + path.strip("/") + "/" if path.strip("/") else "/"
    if path.startswith("/news/"):
        slug = path.split("/")[2]
        by_topic = {"Entertainment": "/news/entertainment/", "Things to do": "/news/things-to-do/", "Recalls": "/news/recalls/",
                    "Money and benefits": "/news/money-and-benefits/", "Schools and child care": "/news/schools-and-child-care/",
                    "Health and safety": "/news/health-and-safety/", "Work and leave": "/news/work-and-leave/"}
        story = next((n for n in globals().get("NEWS_ITEMS", []) if n["slug"] == slug), None)
        h = by_topic.get(news_topic(story)) if story else "/news/things-to-do/" if slug.startswith("this-weekend") else f"/news/{slug}/"
        for name, to in NAV:
            if to == h or (isinstance(to, list) and h in [x[1] for x in to]):
                return name, h
        return "News", "/" if slug == "page" else None
    best = (None, None)
    for name, to in NAV:
        for h in ([x[1] for x in to] if isinstance(to, list) else [to]):
            if path == h or (h != "/" and path.startswith(h) and len(h) > len(best[1] or "")):
                best = (name, h)
    return best


def _menu(path):
    here, item = _menu_here(path)
    path = "/" + path.strip("/") + "/" if path.strip("/") else "/"
    cur = lambda h: "" if h != item else ' aria-current="page"' if h == path else ' aria-current="true"'
    tools = {h: (d, i) for _, h, d, i in FIND}
    out = []
    for name, to in NAV:
        if not isinstance(to, list):
            out.append(f'<a class="nav-top" href="{to}"{cur(to)}>{name}</a>')
            continue
        key = "nav-" + re.sub(r"[^a-z]+", "-", name.lower()).strip("-")
        rows = []
        for t, h, *own in to:
            if h in tools:
                d, i = tools[h]
                rows.append(f'<a href="{h}"{cur(h)}><svg class="nav-ico" viewBox="0 0 24 24" aria-hidden="true">{_FIND_ICONS.get(i, "")}</svg>'
                            f'<span><strong>{t}</strong><small>{own[0] if own else d}</small></span></a>')
            else:
                rows.append(f'<a href="{h}"{cur(h)}>{t}</a>')
        wide = " nav-wide" if any(x[1] in tools for x in to) else ""
        out.append(f'<div class="nav-drop{wide}{" is-here" if name == here else ""}">\n'
                   f'        <button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="{key}">{name}<span class="nav-caret" aria-hidden="true"></span></button>\n'
                   f'        <div class="nav-drop-menu" id="{key}">\n        ' + "\n        ".join(rows) + "\n        </div>\n      </div>")
    return "\n      ".join(out)


def header(path):
    """The page top. write() puts the menu in, lit up for the page's real address."""
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="mark" href="/">Nurtured by Aanchal</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" onclick="var o=this.getAttribute('aria-expanded')==='true';this.setAttribute('aria-expanded',!o);document.body.classList.toggle('nav-open',!o)"><span class="nav-toggle-bars" aria-hidden="true"></span><span class="nav-toggle-label">Menu</span></button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <!--menu-->
      <a class="btn" href="{IG}" target="_blank" rel="noopener">Follow me</a>
    </nav>
  </div>
</header>
{_NAV_JS}
<main>
"""


NEWS = f"""<section class="news" id="newsletter">
  <div class="wrap">
    <h2>Get the good stuff</h2>
    <p>Real mom life, straight to your inbox.</p>
    <p>Our weeknight meals, my workout routine, toddler lunchbox ideas and what's actually working in our week.</p>
    <p>To join, email me with "Subscribe" in the subject line and I'll add you. You can unsubscribe any time by replying "Unsubscribe".</p>
    <p><a class="btn" href="mailto:{EMAIL}?subject=Subscribe&amp;body=Hi%20Aanchal%2C%20please%20add%20me%20to%20your%20newsletter.">Subscribe by email</a> <a class="btn btn-ghost-dark" href="/guides/weeknight-dinner-plan.pdf" download>Get the free dinner plan</a></p>
  </div>
</section>
"""


# Footer (Claude, Jan 1, 2027, Anuj: "footer design looks sloppy"). Four even columns, short labels that fit on one line.
# Each column is a list of (heading, [(label, address), ...]); two headings in one column stack.
FOOT = [
    [("News", [("All news", "/"), ("Recalls", "/news/recalls/"), ("Money", "/news/money-and-benefits/"),
               ("Schools", "/news/schools-and-child-care/"), ("Health and safety", "/news/health-and-safety/"), ("Work and leave", "/news/work-and-leave/")])],
    [("Things to do", [("This weekend", "/news/this-weekend-vancouver-kids/"), ("Outdoors", "/news/outdoor-activities-for-kids-vancouver/"),
                       ("All things to do", "/news/things-to-do/")]),
     ("Entertainment", [("Celebrity parents", "/news/entertainment/")])],
    [("For moms", [("Recipes", "/recipes/"), ("Blog", "/blog/"),
                   ("Newsletter", "/newsletter/"), ("Brands I love", "/brands/"), ("About me", "/about/")])],
    [("B.C. directories", [("Schools", "/schools/"), ("Kindergarten", "/schools/kindergarten-registration/"), ("Daycares", "/childcare/"),
                           ("Walk-in clinics", "/doctors/"),
                           ("Emergency rooms", "/doctors/emergency-departments/")])],
]
FOOT_LEGAL = [("Terms of use", "/terms/"), ("Privacy policy", "/privacy/"), ("Disclosure", "/disclosure/"), ("How we report", "/news/how-we-report/")]
# Logo shapes: Simple Icons (CC0).
_SOCIAL = [
    ("Instagram", IG, "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"),
    ("YouTube", YT, "M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"),
    ("Threads", THREADS, "M18.263 11.097c-.03-3.486-1.92-5.586-5.111-5.586-2.13 0-3.922.963-4.863 2.499l2.062 1.438c.535-.843 1.272-1.543 2.628-1.543 1.528 0 2.318.85 2.544 2.431a15 15 0 0 0-2.236-.173c-4.125 0-6.068 1.867-6.068 4.336s1.943 3.99 4.804 3.99c3.139 0 5.013-2.115 5.781-4.735.798.361 1.348 1.204 1.348 2.47 0 3.387-3.907 5.232-7.22 5.232-4.885 0-8.077-3.207-8.077-8.424 0-6.392 4.223-10.487 9.9-10.487 3.808 0 5.69 1.671 6.97 3.914l2.108-1.475C21.44 2.078 18.331 0 13.663 0 6.227 0 1.168 5.277 1.168 12.934c0 7 4.953 11.066 10.856 11.066 4.878 0 9.809-2.846 9.809-7.716 0-2.545-1.46-4.231-3.569-5.187m-6.33 4.855c-1.077 0-2.026-.512-2.026-1.453 0-1.483 1.822-1.934 3.606-1.934.678 0 1.34.045 1.927.173-.422 1.927-1.671 3.215-3.508 3.214Z"),
]
# The North Shore mountains as seen from Vancouver, the two Lions near the middle.
_RIDGE = """<svg class="foot-ridge" viewBox="0 0 1440 130" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><path class="far" d="M0 134L0 88 60 76 104 82 168 58 214 68 262 50 318 64 372 44 420 56 470 40 508 47 536 36 556 21 572 12 584 18 597 31 611 34 625 23 637 17 651 28 672 41 716 54 770 38 806 47 862 20 900 38 930 30 978 50 1030 36 1068 46 1130 24 1172 40 1210 34 1268 58 1320 48 1376 68 1440 60 1440 134Z"/><path class="near" d="M0 134L0 106 70 92 128 102 210 80 276 96 352 76 430 94 500 82 574 100 656 86 720 94 800 66 850 76 896 58 950 78 1010 70 1084 90 1160 74 1230 92 1310 80 1372 98 1440 88 1440 134Z"/></svg>"""


def footer(scripts=""):
    def group(h, links):
        return f'<h2>{h}</h2>\n        <ul>' + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in links) + "</ul>"
    cols = "\n      ".join("<div>" + "\n        ".join(group(h, l) for h, l in col) + "</div>" for col in FOOT)
    social = "\n        ".join(f'<a href="{u}" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{d}"/></svg><span class="foot-vh">{n}</span></a>' for n, u, d in _SOCIAL)
    legal = "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in FOOT_LEGAL)
    return f"""</main>
<footer class="site-footer">
  {_RIDGE}
  <div class="wrap foot-in">
    <div class="foot-top">
      <div class="foot-brand"><a class="foot-mark" href="/">Nurtured by Aanchal</a><p>News and everyday help for B.C. parents</p></div>
      <div class="foot-reach"><a href="/work-with-me/">Work with me</a><a href="/contact/">Contact</a></div>
      <div class="foot-social">
        {social}
      </div>
    </div>
    <nav class="foot-cols" aria-label="Footer">
      {cols}
    </nav>
  </div>
  <div class="foot-legal">
    <div class="wrap">
      <p>© {date.today().year} Aanchal Bathija, Vancouver, B.C.</p>
      <ul>{legal}<li><button type="button" class="foot-cookies" data-cookie-choices hidden>Cookie choices</button></li></ul>
    </div>
  </div>
</footer>
{scripts}</body>
</html>
"""


FOCAL = json.load(open(os.path.join(os.path.dirname(__file__), "focal.json")))
def _focal(body):
    import re as _re
    def fix(m):
        tag = m.group(0); src = _re.search(r'src="([^"?]+)', tag)
        if src and src.group(1) in FOCAL and "object-position" not in tag:
            return tag.replace("<img ", f'<img style="object-position:{FOCAL[src.group(1)]}" ', 1)
        return tag
    return _re.sub(r"<img [^>]*>", fix, body)

# Italic and accented letters (school names such as W̱SÁNEĆ) have their own small font files, asked for early only on pages that use them.
_ITALIC = re.compile(r'<(?:em|i|cite|address)(?: [^>]*)?>(?!\s*<)|class="(?:[^"]* )?(?:creds|who|meta|asof|r-note|c-loc|tl-grid|bl-why|author-note)[ "]|font-style: ?italic')
_EXT = re.compile("[\u0100-\u0130\u0132-\u0151\u0154-\u02ba\u1e00-\u1eff]")
def _more_fonts(body):
    main = body.split("<body>", 1)[-1]
    names = (["400-italic"] if _ITALIC.search(main) else []) + (["400-ext", "600-ext"] if _EXT.search(re.sub(r"<script.*?</script>", "", main, flags=re.S)) else [])
    tags = "".join(f'<link rel="preload" href="/assets/fonts/poppins-{n}.woff2" as="font" type="font/woff2" crossorigin>\n' for n in names)
    return body.replace('<link rel="stylesheet" href="/assets/site.css', tags + '<link rel="stylesheet" href="/assets/site.css', 1) if tags else body
def write(path, body):
    body = _more_fonts(body)
    body = _focal(body).replace("<!--menu-->", _menu(path), 1).replace('href="/news/"', 'href="/"')   # a writer's link to the old news address goes straight to the home page
    out = path.strip("/")
    if out:
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html") if out else "index.html", "w") as f:
        f.write(body)


def page_title(h1, p):
    return f"""<div class="page-title"><div class="wrap"><h1>{h1}</h1><p>{p}</p></div></div>\n"""


# Instagram's script is never in a page: assets/consent.js loads it after Accept, or when a reader opens one post.
MOTION_JS = '''<script>
(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) { els.forEach(function(e){e.classList.add('in')}); return; }
  var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);
    e.target.querySelectorAll('[data-count]').forEach(function(n){ var t=parseFloat(n.dataset.count), d=+(n.dataset.dec||0), suf=n.dataset.suffix||'', st=null;
      function f(ts){ if(!st) st=ts; var p=Math.min((ts-st)/1200,1); n.textContent=(t*(1-Math.pow(1-p,3))).toFixed(d)+suf; if(p<1) requestAnimationFrame(f); } requestAnimationFrame(f); }); } }); }, {threshold:.2});
  els.forEach(function(e){ io.observe(e) });
})();
</script>
'''


def ig_embed(url, label):
    return (f'<div class="ig-wrap"><blockquote class="instagram-media" data-instgrm-permalink="{url}" data-instgrm-version="14">'
            f'<a href="{url}" style="display:block;padding:20px">{label}</a></blockquote></div>')


def link_list(items, base):
    return '<ul class="list-links">' + "\n".join(
        f'<li><strong><a href="{base}{i["slug"]}/">{html.escape(i["title"])}</a></strong>{html.escape(i["summary"])}</li>'
        for i in items) + "</ul>"


# ================= HOME =================
# The home page is the news page (Anuj, Dec 30, 2026 and Jan 1, 2027). news_extra.build() writes "/" below, after the story pages.
# /news/ itself sends people to "/" (see NEWS_MOVED); every story, topic page and older page keeps its /news/... address.
SITE_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Nurtured by Aanchal", "url": SITE + "/",
    "publisher": PUBLISHER}) + '</script>\n'

# ================= ABOUT (Aanchal's own page; it was the home page until Jan 2027) =================
from about_page import about_html
ABOUT_LD = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "ProfilePage", "url": SITE + "/about/", "mainEntity":
    {"@type": "Person", "name": "Aanchal Bathija", "url": SITE + "/about/", "image": SITE + "/images/aanchal-hero.jpg", "jobTitle": "Content creator",
     "description": "Working mom in Vancouver talking motherhood, marriage, feminism, fitness and South Asian family life.",
     "address": {"@type": "PostalAddress", "addressLocality": "Vancouver", "addressRegion": "BC", "addressCountry": "CA"}, "sameAs": [IG, YT, THREADS]}}) + "</script>\n"
write("/about/", head("About Aanchal Bathija", "Aanchal Bathija is a working mom in Vancouver with 12M+ Reel views, talking motherhood, marriage, feminism and real routines.", "/about/", ABOUT_LD)
      + header("/about/") + about_html(IG, YT, THREADS, EMAIL, AVEE, RECIPES, POSTS) + NEWS + footer(MOTION_JS))

# ================= 404 (GitHub Pages serves /404.html for any address that doesn't exist; Dec 20, 2026) =================
with open("404.html", "w") as _f:
    _f.write(_focal(head("Page not found", "This page doesn't exist on Nurtured by Aanchal. Try the school rankings, news, recipes or the home page.", "/404.html", '<meta name="robots" content="noindex">\n')
      + header("/404/").replace("<!--menu-->", _menu("/404/")) + page_title("This page isn't here", "The link may be old, or the address may have a typo.")
      + '''<section><div class="wrap prose">
    <p>Here's where most people are headed:</p>
    <ul class="nf-links">
      <li><a href="/schools/">B.C. school rankings</a>: find your catchment school and good schools near you</li>
      <li><a href="/childcare/">B.C. child care finder</a>: licensed daycares, home daycares and $10 a Day centres on a map</li>
      <li><a href="/doctors/">Doctors and walk-in clinics</a>: walk-in clinics on a map, and how to get a family doctor</li>
      <li><a href="/">Home page</a>: today's news for B.C. parents, recalls and key dates</li>
      <li><a href="/recipes/">Recipes</a>: quick Indian dinners and toddler meals</li>
      <li><a href="/blog/">Blog</a></li>
      <li><a href="/about/">About Aanchal</a>: her story, her Reels and working with brands</li>
    </ul>
    <p>Looking for something you saw before? Email <a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a> and I'll point you to it.</p>
  </div></section>
''' + footer()))

# ================= RECIPES =================
RECIPE_CATS = [("Weeknight dinners", "weeknight-dinners"), ("Toddler meals", "toddler"), ("Lunchbox", "lunchbox"),
               ("Breakfast", "breakfast"), ("Weekend", "weekend")]
CAT_SLUG = dict(RECIPE_CATS)
import recipe_extra as _RX   # Claude Dec 20: filters, collections, meal plan, toddler box (see CLAUDE-CHANGES.md)
CAT_INTRO = {}   # Aanchal's 2-3 line intro per category slug; the page shows it only once she writes it
def r_card(r, lazy=True):
    alt = f"{EXTRAS_NAME(r)}: recipe title card" if r["image"].startswith("/images/recipes/") else (f"{EXTRAS_NAME(r)}: photo of a similar dish" if r.get("creator") else f"{EXTRAS_NAME(r)} (finished dish)")
    ing = " ".join(re.sub(r"[^a-z ]", " ", i.lower()) for i in r.get("ingredients", []))
    return (f'<a class="r-card" href="/recipes/{r["slug"]}/" data-s="{html.escape(r["title"].lower() + " " + ing)}" data-t="{r["prep"] + r["cook"]}" data-g="{" ".join(_RX.tags(r))}">'
            f'<img src="{r["image"]}" alt="{html.escape(alt)}"{" loading=\"lazy\"" if lazy else ""}><span class="r-meta">{r["prep"] + r["cook"]} min · serves 4</span>'
            f'<h3>{html.escape(r["title"])}</h3></a>')
def EXTRAS_NAME(r):
    try:
        from recipe_extras import EXTRAS as _EX
        return _EX.get(r["slug"], {}).get("name", r["title"]).capitalize()
    except Exception:
        return r["title"]
def cat_chips(cur=None):
    return '<nav class="chips" aria-label="Recipe categories">' + "".join(
        f'<a class="chip{" on" if s == cur else ""}" href="/recipes/{s}/"{" aria-current=\"page\"" if s == cur else ""}>{html.escape(c)}</a>' for c, s in RECIPE_CATS) + "</nav>"

def recipe_grid(items):
    cats = []
    for r in items:
        if r.get("cat") and r["cat"] not in cats:
            cats.append(r["cat"])
    out = ""
    for c in cats:
        cards = "".join(r_card(r) for r in items if r.get("cat") == c)
        s = CAT_SLUG.get(c, c.lower().replace(" ", "-"))
        out += f'<h2 class="r-cat" id="{c.lower().replace(" ", "-")}"><a href="/recipes/{s}/">{html.escape(c)}</a></h2><div class="r-grid">{cards}</div>'
    return out

_quick = sorted([r for r in RECIPES if r["prep"] + r["cook"] <= 30], key=lambda r: r["prep"] + r["cook"])[:6]
_recipe_search = ('<div class="r-search"><label for="rQ" class="sr-lab">Search recipes by name or ingredient</label>'
                  '<input id="rQ" type="search" placeholder="e.g. paneer, dal, 15 minutes" autocomplete="off"><p class="r-none" id="rNone" hidden>No recipe matches that yet.</p></div>')
_recipe_search_js = """<script>(function(){var q=document.getElementById('rQ');if(!q)return;q.addEventListener('input',function(){var v=q.value.trim().toLowerCase(),n=0;
document.querySelectorAll('.r-all .r-card').forEach(function(c){var ok=!v||c.dataset.s.indexOf(v)>-1;c.hidden=!ok;if(ok)n++});
document.querySelectorAll('.r-all .r-cat').forEach(function(h){var g=h.nextElementSibling,any=[].some.call(g.children,function(c){return !c.hidden});h.hidden=g.hidden=!any});
document.getElementById('rNone').hidden=n>0;document.querySelector('.r-quick').hidden=!!v})})();</script>"""
recipes_body = (cat_chips() + _recipe_search + _RX.filter_bar() + _RX.collection_links() + _RX.season_row(RECIPES, r_card) + f'<div class="r-quick"><h2 class="r-cat">Tonight in 30 minutes</h2><div class="r-grid scroller">{"".join(r_card(r, lazy=(i > 1)) for i, r in enumerate(_quick))}</div></div>'
                + f'<div class="r-all">{recipe_grid(RECIPES)}</div>') if RECIPES else """<div class="soon">
      <h3>The first recipes are on their way</h3>
      <p>Each one will have prep and cook times, ingredients, steps and the Reel where I make it.</p>
      <a class="btn" href="#newsletter">Get them by email</a>
    </div>"""
write("/recipes/", head("Recipes", "Weeknight South Asian dinners and toddler meals from a working mom in Vancouver.", "/recipes/")
      + header("/recipes/") + page_title("Recipes", "The South Asian dinners and toddler meals we actually make after work.")
      + f"""<section><div class="wrap">
    {recipes_body}
    <div class="r-intro"><img src="/images/album/lunch.jpg" alt="Aanchal smiling at lunch" loading="lazy"><p>Food in our house is simple, quick and mostly South Asian. These are the dishes I lean on during a busy work week, plus a few my toddler actually eats. When we eat out, it's usually dosa.</p></div>
    <div class="table-life">
      <h2 class="r-cat" style="margin-top:8px">Real life at our table</h2>
      <p class="tl-sub">Not every night is dal and roti. Here's how we actually eat, toddler and all.</p>
      <div class="tl-grid">
        <figure><img src="/images/album/eat-pizza.jpg" alt="Aanchal smiling with pizza and calzone" loading="lazy"><figcaption>Friday night pizza. Balance, right?</figcaption></figure>
        <figure><img src="/images/album/eat-coconut.jpg" alt="Aanchal with fresh coconuts" loading="lazy"><figcaption>Coconut water, always</figcaption></figure>
        <figure><img src="/images/album/cozy-sweater.jpg" alt="Aanchal smiling at brunch" loading="lazy"><figcaption>A slow weekend brunch</figcaption></figure>
      </div>
    </div>
</div></section>
""" + NEWS + footer(_RX.FILTER_JS))

for _c, _s in RECIPE_CATS:
    _items = [r for r in RECIPES if r.get("cat") == _c]
    _ld = "".join('<script type="application/ld+json">' + json.dumps(x) + '</script>\n' for x in (
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Recipes", "item": SITE + "/recipes/"},
            {"@type": "ListItem", "position": 3, "name": _c, "item": f"{SITE}/recipes/{_s}/"}]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": f"{_c} recipes", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": f'{SITE}/recipes/{r["slug"]}/'} for i, r in enumerate(_items, 1)]}))
    _intro = CAT_INTRO.get(_s, "")
    write(f"/recipes/{_s}/", head(f"{_c} recipes", f"{len(_items)} South Asian {_c.lower()} recipes from a working mom in Vancouver, with a mild portion for toddlers.", f"/recipes/{_s}/", _ld)
          + header("/recipes/") + page_title(f"{html.escape(_c)} recipes", f"{len(_items)} recipe{'s' if len(_items) != 1 else ''}")
          + f"""<section><div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/recipes/">Recipes</a> › {html.escape(_c)}</nav>
    {f'<p class="r-cat-intro">{_intro}</p>' if _intro else '<!-- Intro for this category: Aanchal to write (2-3 lines) -->'}
    {cat_chips(_s)}
    <div class="r-grid">{"".join(r_card(r) for r in _items)}</div>
    {'<p>Starting kindergarten in September? <a href="/schools/guides/kindergarten-registration-bc/">Kindergarten registration dates in B.C.</a></p>' if _s == "lunchbox" else ""}
    {_RX.collection_links()}
    <p><a href="/recipes/">All recipes</a></p>
</div></section>
""" + NEWS + footer())
_RX.build(globals())

# ================= BLOG =================
ALBUM_ALT = {
    "eat-coconut.jpg": "Aanchal with fresh coconuts", "eat-pizza.jpg": "Aanchal smiling over pizza night",
    "swing.jpg": "Aanchal on a playground swing with her baby son on her lap", "wedding-veil.jpg": "Aanchal and Anuj on their wedding day",
    "sunglasses-son.jpg": "Aanchal in sunglasses holding her son, both smiling", "aanchal-kitchen.jpg": "Aanchal with her son",
    "family-beach.jpg": "Aanchal, Anuj and their son by the water in Vancouver", "seattle-baby.jpg": "Aanchal lifting her baby son on a Seattle street by the Great Wheel",
    "brooklyn-bridge.jpg": "Aanchal holding her son on the Brooklyn Bridge", "pregnant-market.jpg": "Aanchal pregnant, in a green dress at an outdoor market",
    "sweater-portrait.jpg": "Aanchal smiling in a cozy sweater at a cafe table", "family-festive.jpg": "Aanchal, Anuj and their son dressed up for a festival at home",
    "couple-mountains.jpg": "Aanchal and Anuj with mountains and forest behind them", "newborn-forest.jpg": "Aanchal holding her newborn son in a forest",
    "aanchal-hero.jpg": "Aanchal Bathija", "statue-of-liberty.jpg": "Aanchal in front of the Statue of Liberty",
    "maternity-profile.jpg": "Aanchal in a white dress during her maternity shoot by the sea", "cozy-sweater.jpg": "Aanchal in a cozy sweater",
    "lunch.jpg": "Aanchal and her son at lunch", "maternity-white.jpg": "Aanchal in a white dress during her maternity shoot on a Mexican beach",
}
def img_alt(src, fallback=""):
    return ALBUM_ALT.get(os.path.basename(src.split("?")[0]), fallback)
import social_images as _SOC
POSTS_BY_DATE = sorted(POSTS, key=lambda p: iso(p), reverse=True)
def b_row(p, base="/blog/"):
    img = p.get("image", "/images/aanchal-hero.jpg")
    return (f'<li class="b-row"><a href="{base}{p["slug"]}/"><img src="{img}" alt="{html.escape(img_alt(img, p["title"]))}" loading="lazy" width="88" height="88">'
            f'<span><strong>{html.escape(p["title"])}</strong><small><time datetime="{iso(p)[:10]}">{html.escape(p["date_label"])}</time> · {html.escape(p.get("read", "5 min read"))}</small></span></a></li>')
import blog_extra as _BX   # Claude Dec 20: hub, topics, search (see CLAUDE-CHANGES.md)
_BX.build(globals())

# ================= PARTNERS (paid collabs only; from the Creator Profile) =================
PARTNERS = [
    ("Avee Health", "/images/brands/avee-health.svg", "https://www.avee.health/",
     "Paid UGC video for a BC virtual-care service. They ran it as an ad.", AVEE),
    ("Upyogaa", "/images/brands/upyogaa.png", "https://www.instagram.com/upyogaa_official/",
     "Paid #AD Reel: the magnesium I gifted my mom.", "https://www.instagram.com/reel/DYlRPyHMDeB/"),
    ("Sprout Moms", "/images/brands/sprout-moms.png", "https://youtube.com/shorts/eVKeSiIo-pg",
     "Paid #AD video on the toddler snack struggle.", "https://youtube.com/shorts/eVKeSiIo-pg"),
]
PARTNER_CARDS = '<div class="partner-cards">' + "".join(
    f'''<article class="partner-card"><a class="pc-logo" href="{site}" rel="noopener" target="_blank"><img src="{logo}" alt="{html.escape(n)}" loading="lazy"></a>
      <h3>{html.escape(n)}</h3><p>{html.escape(d)}</p><p><a class="btn btn-ghost-dark" href="{work}" rel="noopener" target="_blank">Watch the video</a></p></article>'''
    for n, logo, site, d, work in PARTNERS) + "</div>"

# ================= SHOP (retired 2026-11-28: everything on it lives on /brands/ and in the newsletter box) =================
def redirect(old, new, title):
    os.makedirs(old.strip("/"), exist_ok=True)
    open(old.strip("/") + "/index.html", "w").write(f'''<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>{title}</title>
<link rel="canonical" href="{SITE}{new}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}"></head>
<body><p>This page has moved to <a href="{new}">{title}</a>.</p></body></html>''')
redirect("/shop/", "/brands/", "Brands I love")
redirect("/blog/i-stopped-trying-to-do-it-all-starting-with-the-cleaning/", "/blog/", "Blog")
# Two stories Anuj had taken down on Jan 1, 2027. Keep these, so old links land on the section page. Don't republish either story.
redirect("/news/bc-assessment-2027-home-value-property-tax-what-to-do/", "/news/money-and-benefits/", "Money and benefits")
redirect("/news/salman-khan-iulia-vantur-new-year-photo-what-he-says-about-kids/", "/news/entertainment/", "Entertainment")

# ================= BRANDS I LOVE (was Deals) =================
DEALS_CTA = ('<section class="deals-cta"><div class="wrap"><p><strong>Brands I love:</strong> '
             'the things our family actually uses, and the brands I\'ve worked with.</p>'
             '<a class="btn btn-ghost-dark" href="/brands/">See the brands</a></div></section>\n')
from deals import BRANDS
def brand_card(b):
    rel = "sponsored noopener" if b["tag"] in ("Affiliate", "Paid partnership") else "noopener"
    why = f'<p class="bl-why">{html.escape(b["why"])}</p>' if b["why"] else ""
    code = f'<p class="bl-code">Use my code <strong>{html.escape(b["code"])}</strong></p>' if b["code"] else ""
    return f'''<article class="bl-card">
      <p class="bl-tag">{html.escape(b["tag"])}</p>
      <h2>{html.escape(b["name"])}</h2>
      <p class="bl-what">{html.escape(b["what"])}</p>{why}{code}
      <a class="btn btn-ghost-dark" href="{b["link"]}" rel="{rel}" target="_blank">{html.escape(b["button"])}</a>
    </article>'''
brands_body = "".join(brand_card(b) for b in BRANDS)
write("/brands/", head("Brands I love", "The brands Aanchal Bathija's family actually uses, and the brands she has worked with.", "/brands/")
      + header("/brands/") + page_title("Brands I love", "The things our family actually uses, and the brands I've worked with.")
      + f"""<section><div class="wrap">
    <div class="bl-grid">{brands_body}</div>
    <p class="note bl-note">Some links here pay me a small commission at no extra cost to you, and paid partnerships are labelled. I only list brands I use or have worked with. <a href="/disclosure/">Full disclosure</a>.</p>
  </div></section>
""" + NEWS + footer())
# old /deals/ address sends visitors to /brands/
os.makedirs("deals", exist_ok=True)
open("deals/index.html", "w").write(f'''<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>Brands I love</title>
<link rel="canonical" href="{SITE}/brands/"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/brands/"></head>
<body><p>This page has moved to <a href="/brands/">Brands I love</a>.</p></body></html>''')

# ================= WORK WITH ME =================
from work_with_me import WWM   # Aanchal's own numbers; each part below shows only once it is filled in
_W = WWM
wwm_kit = f' <a class="btn btn-ghost-dark" href="/{_W["media_kit"]}" download>Download my media kit</a>' if _W["media_kit"] and os.path.exists(_W["media_kit"]) else ""
wwm_rates = html.escape(_W["rates_line"]) if _W["rates_line"] else "Rates are shared by email."
_reach = [(v, n) for v, n in ((_W["site_visitors"], _W["site_visitors_note"]), (_W["subscribers"], _W["subscribers_note"])) if v and n]
wwm_reach = ("".join(f'<div><dt>{html.escape(v)}</dt><dd>{html.escape(n)}</dd></div>' for v, n in _reach)) if _reach else ""
wwm_aud = (f'<section><div class="wrap"><h2 style="font-size:clamp(2rem,4vw,3rem);margin-bottom:16px">Who you reach</h2><ul class="wwm-aud">'
           + "".join(f"<li>{html.escape(x)}</li>" for x in _W["audience"]) + f'</ul><p class="asof">{html.escape(_W["audience_asof"])}</p></div></section>') if _W["audience"] and _W["audience_asof"] else ""
wwm_photo = (f'<div class="wwm-photo"><img src="/{_W["photo"]}" alt="{html.escape(_W["photo_alt"] or "Aanchal Bathija")}" loading="lazy"></div>') if _W["photo"] and os.path.exists(_W["photo"]) else ""
write("/work-with-me/", head("Work with me", "UGC videos, Reels and posts for brands that fit a busy family's week.", "/work-with-me/")
      + header("/work-with-me/") + page_title("Work with me", "UGC videos, Reels and posts, made from the real moments in my life where your product fits.")
      + f"""<section style="padding:0"><div class="offers">
    <article><h3>UGC video</h3><p class="meta">For your ads</p><p>An ad-ready video for your own ads, plus one bonus post on my page.</p></article>
    <article><h3>Video &amp; post</h3><p class="meta">Video + blog or recipe post</p><p>The video, plus a post on this site featuring your product, with the video embedded.</p></article>
    <article><h3>Video, post &amp; newsletter</h3><p class="meta">Full package</p><p>Everything in the video and post package, plus a mention in my Sunday newsletter.</p></article>
  </div></section>

<section class="olive"><div class="wrap">
    <h2 style="font-size:clamp(2rem,4vw,3rem);text-transform:uppercase;margin-bottom:40px">The numbers</h2>
    <dl class="stats">
      <div><dt>12M+</dt><dd>total views across 382 Instagram Reels</dd></div>
      <div><dt>3.6M</dt><dd>views on my most-watched Reel</dd></div>
      <div><dt>23</dt><dd>Reels with more than 100K views each</dd></div>
      <div><dt>4.2K</dt><dd>Instagram followers, growing with every viral Reel</dd></div>{wwm_reach}
    </dl>
    <p class="asof">Public counts as of November 2026.</p>
  </div></section>
{wwm_aud}

<section><div class="wrap about-grid">
    <div>
      {wwm_photo}<h2 style="font-size:clamp(2rem,4vw,3rem);text-transform:uppercase;margin-bottom:20px">A good fit</h2>
      <p>Mom and baby, postpartum recovery, women's health and period care, activewear and fitness, healthy food, family travel, South Asian fashion and beauty, home organization for busy parents, and Vancouver and Canadian brands.</p>
      <p>I only share products I'd actually use, and I don't make health claims about any of them.</p>
      <p style="margin-top:28px"><a class="btn" href="mailto:{EMAIL}?subject=Brand%20collaboration&body=Hi%20Aanchal%2C%0A%0ABrand%3A%20%0AProduct%3A%20%0AWhat%20we%20have%20in%20mind%3A%20%0ATimeline%2Fbudget%3A%20%0A%0AThanks!">Email me about a collab</a>{wwm_kit}</p>
      <p>{wwm_rates}</p>
    </div>
    <div>
      <h3 style="font-size:1.4rem;font-weight:600;margin-bottom:10px">Recent work: Avee Health</h3>
      <p>A paid UGC video for Avee Health, a BC virtual-care service. They ran it as an ad.</p>
      {ig_embed(AVEE, "Watch the Avee Health video on Instagram")}
    </div>
  </div></section>
<section><div class="wrap">
    <h2 style="font-size:clamp(2rem,4vw,3rem);margin-bottom:24px">Brands I've worked with</h2>
    {PARTNER_CARDS}
  </div></section>
""" + footer())

# ================= CONTACT =================
write("/contact/", head("Contact", "Get in touch with Aanchal: brand collaborations, reader stories, recipes or just to say hi.", "/contact/")
      + header("/contact/") + page_title("Let's talk", "Brands, fellow moms, or just saying hi. I read every message.")
      + f"""<section><div class="wrap contact-grid">
    <div>
      <p class="c-direct"><strong>Email me:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a><br>I usually reply within 2–3 working days.</p>
      <div class="c-options">
        <a class="c-opt" href="mailto:{EMAIL}?subject=Brand%20collaboration&body=Hi%20Aanchal%2C%0A%0ABrand%3A%20%0AProduct%3A%20%0AWhat%20we%20have%20in%20mind%3A%20%0ATimeline%2Fbudget%3A%20%0A%0AThanks!"><h3>Brand collaborations</h3><p>UGC videos, Reels, recipe or blog posts, newsletter mentions. Tell me about your product and timeline.</p><span>Email about a collab</span></a>
        <a class="c-opt" href="mailto:{EMAIL}?subject=My%20story%20for%20the%20blog"><h3>Share your story</h3><p>Replying to one of my blog posts? Send your take. With your permission, I may feature it (anonymously if you like).</p><span>Send your story</span></a>
        <a class="c-opt" href="mailto:{EMAIL}?subject=Recipe%20question"><h3>Recipes &amp; questions</h3><p>Tried a recipe, have a question, or want me to make something? I'd love to hear.</p><span>Ask me anything</span></a>
      </div>
      <div class="socials" style="margin-top:20px"><a href="{IG}" rel="noopener" style="border-color:var(--ink)">Instagram</a><a href="{YT}" rel="noopener" style="border-color:var(--ink)">YouTube</a><a href="{THREADS}" rel="noopener" style="border-color:var(--ink)">Threads</a></div>
    </div>
    <div>{photo("hero", "Aanchal Bathija")}<p class="c-loc">Based in Vancouver, BC. Working with brands across Canada and the US.</p></div>
  </div></section>
""" + footer())

# ================= TERMS, PRIVACY, DISCLOSURE (words and dates live in legal_pages.py) =================
import legal_pages as _LG
for _p, _t, _d, _s, _f in (
        ("/terms/", "Terms of use", "The rules for using nurturedbyaanchal.com: information, not advice, what you may reuse, how to ask for a takedown, and the limits on our responsibility.", "The rules for using this site, in plain words.", _LG.terms),
        ("/privacy/", "Privacy policy", "What Nurtured by Aanchal collects when you email, subscribe or browse the site, who else sees it, and how to have it corrected or deleted.", "What this site collects, who else sees it, and how to have it deleted.", _LG.privacy),
        ("/disclosure/", "Disclosure", "How Nurtured by Aanchal handles affiliate links, gifts, hosted visits, paid partnerships and ads.", "How I handle affiliate links, gifts, hosted visits, paid partnerships and ads.", _LG.disclosure)):
    write(_p, head(_t, _d, _p) + header(_p) + page_title(_t, _s) + _f(EMAIL) + footer())

# ================= BLOG POST PAGES =================
FOLLOW_BOX = (f'<div class="ask"><h3>Want more like this?</h3><p>I share the real side of being a working mom every week on Instagram.</p>'
              f'<p><a class="btn" href="{IG}" target="_blank" rel="noopener">Follow me on Instagram</a></p></div>')
def bullets_html(val):
    """A paragraph whose lines start with '•' becomes a lead paragraph plus a real list (same wording)."""
    if "•" not in val:
        return f"<p>{val}</p>"
    parts = [x.strip() for x in re.split(r"<br\s*/?>", val)]
    if not any(x.startswith("•") for x in parts):
        return f"<p>{val}</p>"
    lead = [x for x in parts if x and not x.startswith("•")]
    items = [x.lstrip("•").strip() for x in parts if x.startswith("•")]
    if lead and parts[0].startswith("•"):
        return f"<p>{val}</p>"    # mixed order: leave as written
    return (f"<p>{' '.join(lead)}</p>" if lead else "") + '<ul class="bul">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def render_blocks(blocks):
    out = []
    for b in blocks:
        kind, val = b[0], b[1]
        if kind == "p":
            out.append(bullets_html(val))
        elif kind == "h":
            out.append(f'<h2 id="{re.sub(r"[^a-z0-9]+", "-", val.lower().replace(chr(39), "").replace(chr(8217), "")).strip("-")[:60]}">{html.escape(val)}</h2>')
        elif kind == "quote":
            out.append(f'<blockquote class="pull">{html.escape(val)}</blockquote>')
        elif kind == "yt":
            out.append(f'<div class="yt" data-yt="{val}" data-title="{html.escape(re.sub(r"<[^>]+>", "", b[2]))}"><a class="yt-link" href="https://www.youtube.com/watch?v={val}" rel="noopener">Watch this video on YouTube</a></div><p class="credit">{b[2]}</p>')
        elif kind == "img":
            out.append(f'<figure class="post-img"{chr(32) + 'style="margin:0 0 20px"' if len(b) > 3 else ""}><img src="{val}" alt="{html.escape(b[2] or img_alt(val))}"{f' width="{b[3][0]}" height="{b[3][1]}" style="width:100%;height:auto"' if len(b) > 3 else ""} loading="lazy"></figure>')
        elif kind == "ig":
            out.append(ig_embed(val, html.escape(b[2])))
        elif kind == "table":
            th = "".join(f"<th scope=\"col\">{html.escape(c)}</th>" for c in val)
            rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2])
            out.append(f'<div class="tbl-scroll" role="region" aria-label="{html.escape(b[3] if len(b) > 3 else "Table")}" tabindex="0"><table class="glance"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif kind == "faq":
            out.append('<div class="faqs">' + "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in val) + '</div>')
        elif kind == "think":
            out.append(f'<div class="ask think"><h3>What I think</h3><p>{val}</p></div>')
        elif kind == "ask":
            out.append(f'<div class="ask"><h3>{html.escape(val)}</h3><p>{b[2]}</p><p class="follow-line">Follow me on Instagram for more like this, and tell me yours in a DM.</p><p><a class="btn" href="{IG}" target="_blank" rel="noopener">Follow me on Instagram</a> <a class="btn btn-ghost-dark" href="mailto:{EMAIL}?subject={html.escape(val)}">Email me</a></p></div>')
    return "\n    ".join(out)

def crumbs(section, sec_path, title, path):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": section, "item": SITE + sec_path},
        {"@type": "ListItem", "position": 3, "name": title, "item": SITE + path}]}) + '</script>\n'

AUTHOR_BOX = f"""<aside class="author-box"><img src="/{PHOTOS['about']}" alt="Aanchal Bathija" loading="lazy" width="72" height="72">
      <div><p><strong>Aanchal Bathija</strong> is a working mom in Vancouver who writes about family, marriage and South Asian family life, with the research behind it.</p>
      <p><a href="/about/">About me</a> · <a href="{IG}" rel="noopener">Instagram</a> · <a href="{YT}" rel="noopener">YouTube</a></p></div></aside>"""
for p in POSTS:
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
          "description": p["summary"], "datePublished": iso(p), "dateModified": iso(p, "updated"),
          "author": AUTHOR, "publisher": PUBLISHER, "inLanguage": "en-CA",
          "mainEntityOfPage": f'{SITE}/blog/{p["slug"]}/'}
    _soc = _SOC.make(p["slug"], p["title"], p.get("image"))
    ld["image"] = [SITE + _soc] + ([SITE + p["image"]] if p.get("image", "").startswith("/") else [])
    extra = (f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' + article_meta(p, "Blog") + _BX.post_crumb_ld(SITE, p) + _BX.faq_ld(p)
             + f'<meta property="og:image" content="{SITE}{_soc}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n')
    _disc = (f'<p class="disclosure">{html.escape(p["disclosure"])} <a href="/disclosure/">Disclosure</a>.</p>' if p.get("disclosure") else "")
    write(f'/blog/{p["slug"]}/', head(p.get("seo_title") or p["title"], p["summary"], f'/blog/{p["slug"]}/', extra)
          + header("/blog/") + page_title(html.escape(p["title"]), html.escape(p["summary"])).replace('class="page-title"','class="page-title post-title"').replace('<div class="wrap"><h1>', '<div class="wrap">' + _BX.page_crumbs(p) + '<h1>', 1)
          + f"""<section><div class="wrap prose post">
    {byline(p, p.get("read","5 min read"))}
    {_BX.topic_chip(p)}
    {_disc}
    {_BX.short_answer(p)}
    {_BX.style_pushback(_BX.add_transcripts(p, render_blocks(p["blocks"])))}
    {"" if any(b[0] == "ask" for b in p["blocks"]) else FOLLOW_BOX}
    {_BX.reply_form(p["title"])}
    {_BX.offer_line(_BX.topic_of(p))}
    {AUTHOR_BOX}
  </div></section>
""" + _BX.keep_reading(p, POSTS_BY_DATE, b_row) + DEALS_CTA + NEWS + footer())

# ================= DRAFT POSTS (preview only, waiting for Aanchal's approval) =================
for p in DRAFT_POSTS:
    extra = '<meta name="robots" content="noindex, nofollow">\n'
    _h = re.sub(r'<meta name="robots" content="index[^"]*">\n?', '', head(p["title"], p["summary"], f'/blog/{p["slug"]}/', extra))
    write(f'/blog/{p["slug"]}/', _h
          + header("/blog/") + page_title(html.escape(p["title"]), html.escape(p["summary"])).replace('class="page-title"','class="page-title post-title"')
          + f"""<section><div class="wrap prose post">
    <p class="note"><strong>Draft for review.</strong> This page is not published or listed anywhere yet.</p>
    <p class="meta-line">By Aanchal Bathija · {p.get("read","5 min read")}</p>
    {render_blocks(p["blocks"])}
  </div></section>
""" + NEWS + footer())

# ================= NEWS =================
from news import NEWS as _NEWS_RAW
NEWS_TOPICS = ["Recalls", "Money and benefits", "Schools and child care", "Things to do", "Entertainment", "Health and safety", "Work and leave"]
_TOPIC_SLUGS = {
    "Money and benefits": ("bank-of-canada", "icbc-", "canada-child-benefit", "education-savings-grant", "hunger-report"),
    "Schools and child care": ("kindergarten", "sex-ed", "school-rankings", "child-care", "west-heights"),
    "Things to do": ("christmas-markets", "mount-seymour", "obounce", "robson-square", "langley-christmas", "surrey-civic",
                     "outdoor-activities", "things-to-do", "washington-permanent-standard-time"),
    "Health and safety": ("earthquakes", "e-scooter", "pacific-blue-cross", "nicu"),
    "Work and leave": ("ei-maternity",),
}
def news_topic(n):
    """One topic per story: explicit 'topic' field first, then recalls by slug, then the lists above."""
    if n.get("topic"):
        return n["topic"]
    if "recall" in n["slug"]:
        return "Recalls"
    for tp, keys in _TOPIC_SLUGS.items():
        if any(k in n["slug"] for k in keys):
            return tp
    return "Health and safety"
NEWS_SIGNUP = f"""<section class="news" id="newsletter">
  <div class="wrap">
    <h2>The Sunday brief for B.C. parents</h2>
    <p>Recalls to check, dates to know and what to do with the kids this weekend. One email every Sunday.</p>
    <p>To join, email me with "Subscribe" in the subject line and I'll add you. You can unsubscribe any time by replying "Unsubscribe".</p>
    <p><a class="btn" href="mailto:{EMAIL}?subject=Subscribe%20to%20the%20Sunday%20brief&amp;body=Hi%20Aanchal%2C%20please%20add%20me%20to%20the%20Sunday%20brief.">Get the Sunday brief</a></p>
  </div>
</section>
"""
import news_extra as _NX   # news hub, topic pages, recall tracker, weekend page, key dates (Claude, Dec 20, 2026)
def news_crumb(topic=None):
    return _NX.crumb_html(topic)
NEWS_ITEMS = sorted(_NEWS_RAW, key=lambda n: n.get("published") or n["date"], reverse=True)  # newest first
picks_cards = ''.join(f'<a class="b-card" href="/news/{pg["slug"]}/"><img src="{pg["image"].replace("?width=1200", "?width=640")}" alt="{html.escape(pg["image_alt"])}" loading="lazy"><h3><span class="tag-picks">Picks</span> {html.escape(pg["title"])}</h3><p>{html.escape(pg["date_label"])} · {html.escape(pg["summary"])}</p></a>' for pg in PICKS)
picks_block = f'<h2 class="d-group" id="picks">Product picks</h2><p class="note">{html.escape(PICKS_DISCLOSURE)}</p><div class="b-grid">{picks_cards}</div>' if PICKS else ''
def card_img(u):
    """Smaller image for list cards (Wikimedia and Unsplash resize on request)."""
    return u.replace("?width=1200", "?width=640").replace("w=1200", "w=640")
news_body = ('<div class="b-grid">' + ''.join(f'<a class="b-card" href="/news/{n["slug"]}/"><img src="{card_img(n["image"])}" alt="{html.escape(n["image_alt"])}" {"fetchpriority=" + chr(34) + "high" + chr(34) if i == 0 else "loading=" + chr(34) + "lazy" + chr(34)}><span class="topic-label">{html.escape(news_topic(n))}</span><h3>{html.escape(n["title"])}</h3><p>{html.escape(n["date_label"])} · {html.escape(n["summary"])}</p></a>' for i, n in enumerate(NEWS_ITEMS)) + '</div>') if NEWS_ITEMS else '<div class="soon"><h3>First stories coming soon</h3></div>'
# The news page (the home page) is written by news_extra.build() below, after the story pages.

# ================= GUIDE LAYOUT (card-based holiday guide) =================
GUIDE_LABELS = {  # defaults = the Christmas guide's wording; a guide module overrides any of these in LABELS
    "kicker": "December 2026 &middot; Metro Vancouver", "picks_h": "My top 5 for families",
    "more": "Hours, details and toddler tips", "kids": "With little ones:", "free_toggle": "Free only",
    "note_h": "Not happening this year:", "tips_h": "Tips for going with toddlers", "faq_h": "Questions parents ask",
    "ask_h": "Which one is your family's favourite?",
    "ask_p": "Tell me the market or light show you go back to every year, or a hidden gem I missed, and I'll add the best ones.",
    "fine": "Prices are before tax and fees unless noted, checked on organizers' sites on {date}. Plans change, so check the event's page before you go.",
}
def guide_mod(n):
    import importlib
    return importlib.import_module(n.get("guide", "xmas_guide"))
def guide_html(n):
    G = guide_mod(n)
    L = {**GUIDE_LABELS, **getattr(G, "LABELS", {})}
    LD = getattr(G, "EVENT_LD", {})
    has_free = any(e["badge"] == "Free" for e in G.EVENTS)
    ev = {e["id"]: e for e in G.EVENTS}
    def card(e):
        free = ' is-free' if e["badge"] == "Free" else ''
        return f"""<article class="g-card{free}" data-free="{'1' if e['badge']=='Free' else '0'}" id="ev-{e['id']}">
      {('<div class="g-photo g-ig">' + ig_embed(e['photo'][0][3:], e['name']) + f'<span class="g-badge">{e["badge"]}</span></div>') if e['photo'][0].startswith('ig:') else f'<div class="g-photo"><img src="{e["photo"][0]}" alt="{html.escape(e["name"])}" loading="lazy" referrerpolicy="no-referrer"><span class="g-badge">{e["badge"]}</span></div>'}
      <div class="g-body">
        <h3>{html.escape(e['name'])}</h3>
        <p class="g-meta"><span class="g-where">{html.escape(LD.get(e['id'],(0,0,e['city']))[2])}</span><br>{html.escape(e['dates'])}</p>
        <p class="g-price">{html.escape(e['price'])}</p>
        <p>{html.escape(e['why'])}</p>
        <a class="btn g-cta" href="{e['url']}" target="_blank" rel="noopener">{e['cta']}</a>
        <details class="g-more"><summary>{L['more']}</summary>{f'<p><strong>{L["kids"]}</strong> {html.escape(e["kids"])}</p>' if e.get('kids') else ''}<p>{e['more']}</p></details>
        <p class="g-credit">{e['photo'][1]}</p>
      </div></article>"""
    picks = "".join(f'<li><a href="#ev-{i}"><span class="g-pick-name">{html.escape(ev[i]["name"])}</span><span class="g-pick-badge">{ev[i]["badge"]}</span><span class="g-pick-why">{html.escape(why)}</span></a></li>' for i, why in G.PICKS)
    chips = "".join(f'<a href="#sec-{k}">{t}</a>' for k, t in G.SECTIONS)
    secs = "".join(f'<section class="g-sec" id="sec-{k}"><h2>{t}</h2><div class="g-grid">' + "".join(card(e) for e in G.EVENTS if e["sec"] == k) + '</div></section>' for k, t in G.SECTIONS)
    tips = "".join(f"<li>{html.escape(t)}</li>" for t in G.TIPS)
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in G.FAQ)
    return f"""<div class="guide">
  <header class="g-hero"><img src="{n['image']}" alt="{html.escape(n['image_alt'])}"><div class="g-hero-txt">
    {news_crumb()}<p class="g-kicker">{L['kicker']}</p><h1>{html.escape(n['title'])}</h1>
    <p class="g-by">By <a href="/about/">Aanchal Bathija</a> &middot; Updated {n['date_label']} &middot; {n.get('read','')}</p></div>
    <p class="g-hero-credit">{n['credit']}</p></header>
  <div class="wrap g-wrap">
    <p class="g-intro">{html.escape(G.INTRO)}</p>
    <div class="g-picks"><h2>{L['picks_h']}</h2><ol>{picks}</ol></div>
    <nav class="g-chips" aria-label="Jump to">{chips}{f'<button type="button" class="g-free-toggle" aria-pressed="false">{L["free_toggle"]}</button>' if has_free else ''}</nav>
    {secs}
    {f'<p class="g-note"><strong>{L["note_h"]}</strong> {html.escape(G.NOT_THIS_YEAR)}</p>' if getattr(G, 'NOT_THIS_YEAR', '') else ''}
    <div class="g-tips"><h2>{L['tips_h']}</h2><ul>{tips}</ul></div>
    <div class="g-faq"><h2>{L['faq_h']}</h2>{faq}</div>
    <div class="ask"><h3>{L['ask_h']}</h3><p>{L['ask_p']}</p>
      <p><a class="btn" href="{IG}" target="_blank" rel="noopener">Follow me on Instagram</a></p></div>
    <p><small>{L['fine'].format(date=n['date_label'])}</small></p>
  </div></div>
<script>(function(){{var b=document.querySelector('.g-free-toggle');if(!b)return;b.addEventListener('click',function(){{var on=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',on);document.querySelectorAll('.g-card').forEach(function(c){{c.hidden=on&&c.dataset.free!=='1';}});}});}})();</script>"""

_NX.prepare(NEWS_ITEMS)
for n in NEWS_ITEMS:
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": n["title"],
          "description": n["summary"], "datePublished": iso(n), "dateModified": iso(n, "updated"),
          "image": [absurl(n["image"])], "author": AUTHOR, "publisher": PUBLISHER, "inLanguage": "en-CA",
          "articleSection": news_topic(n), "isAccessibleForFree": True,
          "citation": [u for _, u in n["sources"]],
          "mainEntityOfPage": f'{SITE}/news/{n["slug"]}/'}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<meta property="og:image" content="{absurl(n["image"])}">\n' + (f'<meta property="og:image:width" content="{n["image_size"][0]}">\n<meta property="og:image:height" content="{n["image_size"][1]}">\n' if n.get("image_size") else "") + article_meta(n, "News") + _NX.crumb_ld(SITE, [("Home", "/")] + ([(news_topic(n), f"/news/{_NX.TOPIC_SLUG[news_topic(n)]}/")] if news_topic(n) in _NX.TOPIC_SLUG else []) + [(n["title"], f'/news/{n["slug"]}/')])
    _faq = [q for b in n["blocks"] if b[0] == "faq" for q in b[1]]
    if _faq:
        extra += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in _faq]}) + '</script>\n'
    srcs = "".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(l)}</a></li>' for l, u in n["sources"])
    if n.get("layout") == "schools":
        import schools_page as _SP
        write(f'/news/{n["slug"]}/', head(n["title"], n["summary"], f'/news/{n["slug"]}/', extra + _SP.ld(n, SITE)) + header("/news/")
              + _SP.page(n).replace('<h1', news_crumb(news_topic(n)) + '<h1', 1) + NEWS_SIGNUP + footer())
        SCHOOL_PATHS = _SP.build_all(write, head, header, footer, NEWS)
        continue
    if n.get("layout") == "guide":
        _G = guide_mod(n)
        _LD, _type = getattr(_G, "EVENT_LD", {}), getattr(_G, "SCHEMA", "Event")
        def _item(e):
            addr = {"@type": "PostalAddress", "addressLocality": e["city"], "addressRegion": "BC", "addressCountry": "CA"}
            if _type == "Event":
                return {"@type": "Event", "name": e["name"], "url": e["url"],
                 "startDate": _LD[e["id"]][0], "endDate": _LD[e["id"]][1],
                 "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
                 "location": {"@type": "Place", "name": _LD[e["id"]][2], "address": addr},
                 "description": e["why"], "isAccessibleForFree": e["badge"] == "Free",
                 "organizer": {"@type": "Organization", "name": _LD[e["id"]][2], "url": e["url"]},
                 "performer": {"@type": "PerformingGroup", "name": _LD[e["id"]][2]},
                 "offers": dict({"@type": "Offer", "url": e["url"], "availability": "https://schema.org/InStock", "validFrom": _LD[e["id"]][0]},
                                **({"price": "0", "priceCurrency": "CAD"} if e["badge"] == "Free" else {})),
                 **({"image": (SITE + e["photo"][0]) if e["photo"][0].startswith("/") else e["photo"][0]} if not e["photo"][0].startswith("ig:") else {})}
            it = {"@type": _type, "name": e["name"], "url": e["url"], "description": e["why"]}
            if not e["photo"][0].startswith("ig:"): it["image"] = e["photo"][0]
            if _type != "Movie": it["address"] = addr
            return it
        _evld = {"@context": "https://schema.org", "@type": "ItemList", "name": n["title"], "itemListElement": [
            {"@type": "ListItem", "position": i, "item": _item(e)} for i, e in enumerate(_G.EVENTS, 1)]}
        extra += f'<script type="application/ld+json">{json.dumps(_evld)}</script>\n'
        write(f'/news/{n["slug"]}/', head(n["title"], n["summary"], f'/news/{n["slug"]}/', extra) + header("/news/")
              + guide_html(n) + f'<section><div class="wrap prose"><h2>Sources</h2><ul class="sources">{srcs}</ul></div></section>' + _NX.related_html(n, globals()) + NEWS_SIGNUP + footer())
        continue
    write(f'/news/{n["slug"]}/', head(n["title"], n["summary"], f'/news/{n["slug"]}/', extra)
          + header("/news/") + page_title(html.escape(n["title"]), html.escape(n["summary"])).replace('class="page-title"','class="page-title post-title"').replace('<h1>', news_crumb(news_topic(n)) + '<h1>', 1)
          + f"""<section><div class="wrap prose post">
    {_NX.ended_html(n)}{byline(n, n.get("read","4 min read"))}{_NX.author_note(n)}{f'<div class="short-answer"><p>{n["answer"]}</p></div>' if n.get("answer") else ""}
    <figure class="post-img"{' style="margin:0 0 24px"' if n.get("image_size") else ""}><img src="{n["image"]}" alt="{html.escape(n["image_alt"])}"{f' width="{n["image_size"][0]}" height="{n["image_size"][1]}" style="width:100%;height:auto"' if n.get("image_size") else ""}><figcaption class="credit">{n["credit"]}</figcaption></figure>
    {render_blocks(n["blocks"])}
    <h2>Sources</h2><ul class="sources">{srcs}</ul>
    <p><small>The sources for this story are listed above. Check them, and any official notice, before you act on it. Nothing here is legal, financial or medical advice. <a href="/news/how-we-report/">How we report</a> · <a href="/news/how-we-report/#corrections">Ask for a correction</a>.</small></p>
  </div></section>
""" + _NX.related_html(n, globals()) + NEWS_SIGNUP + footer())

_NX.build(globals())          # home page (news) + /news/page/N/, topic pages, recall tracker, weekend page, key dates, CCB dates, how we report
# ================= PRODUCT PICKS PAGES =================
def pick_photo(ph, lead=False):
    """A photo on a picks page. Never a shop's product photo: only pictures the site may use, with a credit."""
    if not ph: return ""
    w, h = ph["image_size"]
    return (f'<figure class="post-img" style="margin:0 0 24px"><img src="{html.escape(ph["image"])}" alt="{html.escape(ph["image_alt"])}" width="{w}" height="{h}" style="width:100%;height:auto"'
            + ('' if lead else ' loading="lazy"') + f'><figcaption class="credit">{ph["credit"]}</figcaption></figure>\n')
for pg in PICKS:
    url = f'{SITE}/news/{pg["slug"]}/'
    item_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": pg["title"], "itemListElement": [
        {"@type": "ListItem", "position": i, "name": pr["name"], "url": f'{url}#pick-{i}'} for i, pr in enumerate(pg["products"], 1)]}
    art_ld = {"@context": "https://schema.org", "@type": "Article", "headline": pg["title"], "description": pg["summary"],
              "datePublished": iso(pg), "dateModified": iso(pg, "updated"), "image": [pg["image"]],
              "author": AUTHOR, "publisher": PUBLISHER, "inLanguage": "en-CA", "mainEntityOfPage": url}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg["faqs"]]}
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (art_ld, item_ld, faq_ld))
    extra += f'<meta property="og:image" content="{pg["image"]}">\n' + article_meta(pg, "Product picks")
    table = "".join(f'<tr><th><a href="#pick-{i}">{html.escape(pr["short"])}</a></th><td>{html.escape(pr["best_for"])}</td></tr>' for i, pr in enumerate(pg["products"], 1))
    secs = ""
    for i, pr in enumerate(pg["products"], 1):
        secs += f"""<div class="pick" id="pick-{i}">
    <h2>{i}. {html.escape(pr["name"])}</h2>
    <p><strong>Best for:</strong> {html.escape(pr["best_for"])}</p>
    <p><strong>What it is.</strong> {html.escape(pr["what"])}</p>
    <p><strong>Who it suits.</strong> {html.escape(pr["who"])}</p>
    <p><strong>What buyers like.</strong> {html.escape(pr["likes"])}</p>
    <p><strong>Common complaints.</strong> {html.escape(pr["complaints"])}</p>
    <p><strong>Tip.</strong> {html.escape(pr["tip"])}</p>
    <div class="ask think"><h3>My take</h3><p>{html.escape(pr["take"])}</p></div>
    <p><a class="btn" href="{pr["link"]}" rel="noopener" target="_blank">{html.escape(pr["link_label"])}</a></p>
    <p><small>{html.escape(pr["link_note"])}</small></p>
  </div>
""" + pick_photo(pg.get("photos", {}).get(f"pick-{i}"))
    intro = "".join(f"<p>{x}</p>" for x in pg["intro"])
    choose = "".join(f"<p>{x}</p>" + (pick_photo(pg.get("photos", {}).get("choose")) if k == 0 else "") for k, x in enumerate(pg["choose"]))
    faqs = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in pg["faqs"])
    rel = "".join(f'<li><a href="{u}">{html.escape(l)}</a></li>' for l, u in pg["related"])
    srcs = "".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(l)}</a></li>' for l, u in pg.get("sources", []))
    write(f'/news/{pg["slug"]}/', head(pg["title"], pg["summary"], f'/news/{pg["slug"]}/', extra)
          + header("/news/") + page_title(html.escape(pg["title"]), html.escape(pg["summary"])).replace('class="page-title"', 'class="page-title post-title"').replace('<h1>', news_crumb("Product picks") + '<h1>', 1)
          + f"""<section><div class="wrap prose post picks-page">
    <p class="meta-line"><span class="tag-picks">Picks</span> By <a href="/about/" rel="author">Aanchal Bathija</a> · Last updated <time datetime="{iso(pg, 'updated')}">{html.escape(pg["updated_label"])}</time> · {pg.get("read", "6 min read")}</p>
    <p class="note">{html.escape(PICKS_DISCLOSURE)}</p>
    {pick_photo(pg, lead=True)}{intro}
    <h2>Quick picks</h2>
    <table class="subs"><thead><tr><th>Product</th><td><strong>Best for</strong></td></tr></thead><tbody>{table}</tbody></table>
    {secs}
    <h2>How to choose</h2>
    {choose}
    <h2>FAQs</h2><div class="faqs">{faqs}</div>
    <h2>More from Nurtured by Aanchal</h2><ul>{rel}</ul>
    <h2>Sources</h2><ul class="sources">{srcs}</ul>
    <aside class="from-a"><img src="/images/aanchal-hero.jpg" alt="Aanchal Bathija"><div><strong>About me</strong><p>I'm Aanchal, a working mom in Vancouver with a full-time job in home insurance and a 2-year-old son. <a href="/about/">Read my story</a>.</p></div></aside>
    <p><small>Product details and buyers' comments come from shop listings and customer reviews read on {html.escape(pg["date_label"])}, and can change. The links go to the makers' own websites, and I don't earn anything from them.</small></p>
  </div></section>
""" + NEWS_SIGNUP + footer())

# ================= RECIPE PAGES (Google recipe rich results) =================
from recipe_extras import EXTRAS
from recipe_methods import METHODS
for _r in RECIPES:
    _r.update(METHODS.get(_r['slug'], {}))

def mins(n):
    return f"PT{n}M"


# ---- recipe servings scaling (2 / 4 toggle) ----
_FRAC = {"½": .5, "¼": .25, "¾": .75, "⅓": 1/3, "⅔": 2/3}
_N = r"(?:\d+(?:\.\d+)?[½¼¾⅓⅔]?|[½¼¾⅓⅔])"
_QTY = re.compile(rf"^\s*({_N})(?:\s*(?:[–-]|to)\s*({_N}))?(?=\s|$)")
UNITS = {"litre", "litres", "liter", "liters", "tsp", "tbsp", "cup", "cups", "ml", "l", "g", "kg", "oz", "lb", "inch", "pinch", "can", "cans", "clove", "cloves", "sprig", "sprigs", "bunch", "handful"}
SPOONS = {"tsp", "tbsp", "ml", "g", "kg", "oz", "lb", "inch", "pinch", "litre", "litres", "liter", "liters"}
HALF_OK = {"onion", "onions", "tomato", "tomatoes", "lemon", "lemons", "potato", "potatoes", "lime", "limes", "cucumber", "carrot", "carrots"}
SINGULAR = {"cups": "cup", "cans": "can", "cloves": "clove", "sprigs": "sprig", "onions": "onion", "tomatoes": "tomato",
            "eggs": "egg", "chillies": "chilli", "potatoes": "potato", "carrots": "carrot", "leaves": "leaf",
            "lemons": "lemon", "limes": "lime", "slices": "slice", "pieces": "piece", "cucumbers": "cucumber", "bananas": "banana"}
def _num(t):
    whole = re.match(r"\d+(?:\.\d+)?", t)
    v = float(whole.group()) if whole else 0.0
    if t and t[-1] in _FRAC: v += _FRAC[t[-1]]
    return v
def _kind(rest):
    w = rest.strip().split()
    first = w[0].lower().strip("(),") if w else ""
    if first in SPOONS: return "spoon"
    if first in ("cup", "cups"): return "cup"
    if first in UNITS: return "unit"
    noun = next((x.lower().strip("(),") for x in w if x.lower().strip("(),") not in ("small", "medium", "large", "big", "ripe", "fresh", "whole", "green", "red")), "")
    return "half" if noun in HALF_OK else "count"
def fmt_qty(v, kind="spoon", unit=""):
    if kind == "count":
        v = max(1.0, round(v))
    elif kind == "half":
        v = max(0.5, round(v) if v >= 3 else round(v * 2) / 2)
    elif kind in ("spoon", "unit"):
        if unit in ("g", "ml") and v >= 50:
            v = round(v / 25) * 25
        else:
            v = round(v) if v >= 3 else (round(v * 2) / 2 if v >= 1 else v)
    if v >= 10: return str(round(v))
    if kind == "cup":
        n = round(v * 3)
        if abs(v * 3 - n) < 0.06 and n % 3:
            w = n // 3; return (str(w) if w else "") + ("⅓" if n % 3 == 1 else "⅔")
    q = max(round(v * 4) / 4, 0.25)
    w, f = int(q), round(q - int(q), 2)
    g = {0.25: "¼", 0.5: "½", 0.75: "¾"}.get(f, "")
    return (str(w) if w else "") + g
PLURAL = {v: k for k, v in SINGULAR.items()}
SINGULAR.update({"pods": "pod", "sticks": "stick", "bay": "bay"})
PLURAL.update({"pod": "pods", "stick": "sticks"})
_ADJ = {"small", "medium", "large", "big", "ripe", "fresh", "whole", "green", "red", "dried", "dry"}
_SKIP = {"tsp", "tbsp", "cup", "cups", "g", "ml", "inch", "garlic", "cardamom", "curry", "kidney"}
def _fix_plural(rest, val):
    table = SINGULAR if val <= 1 else PLURAL
    parts = re.split(r"(\s+)", rest); seen = 0
    for i, w in enumerate(parts):
        if not w.strip(): continue
        seen += 1
        if seen > 4: break
        bare = re.sub(r"[(),]", "", w)
        if bare in table:
            parts[i] = w.replace(bare, table[bare]); break
        if bare.lower() in ("tsp", "tbsp", "g", "ml", "inch"):
            break  # "2 tsp onion paste": the amount belongs to the unit, the noun stays singular
        if bare.lower() not in _ADJ and bare.lower() not in _SKIP: break
    return "".join(parts)
def ing_html(text, base, target):
    """Wrap the leading quantity in a span the servings toggle can rescale."""
    m = _QTY.match(text)
    if not m:
        return html.escape(text)
    a = _num(m.group(1)); b = _num(m.group(2)) if m.group(2) else None
    sep = (" to " if " to " in m.group(0) else "–") if b is not None else ""
    rest = text[m.end():]
    kind = _kind(rest)
    k = target / base
    unit = rest.strip().split()[0].lower() if rest.strip() else ""
    if unit == "tbsp" and a * k < 1 and (b is None or b * k < 1):
        a, b, rest = a * 3, (b * 3 if b is not None else None), rest.replace("tbsp", "tsp", 1)
        k_tsp = True
    lo = fmt_qty(a * k, kind, unit); hi = fmt_qty(b * k, kind, unit) if b is not None else None
    shown = lo + (sep + hi if hi is not None and hi != lo else "")
    top = _num(re.split("–| to ", shown)[-1].strip()) if shown else 0
    data = f'data-a="{a}" data-k="{kind}"' + (f' data-b="{b}" data-sep="{sep}"' if b is not None else "")
    return (f'<span class="q" {data}>{shown}</span><span class="r" data-r="{html.escape(rest)}">'
            f'{html.escape(_fix_plural(rest, top))}</span>')
def ing_text(text, base, target):
    return re.sub(r"<[^>]+>", "", html.unescape(ing_html(text, base, target)))
SERVE_JS = """<script>
(function(){
var SG=""" + json.dumps(SINGULAR) + """,PL={};for(var x in SG)PL[SG[x]]=x;
var ADJ=/^(small|medium|large|big|ripe|fresh|whole|green|red|dried|dry)$/;
function F(v,k,u){if(k=='count')v=Math.max(1,Math.round(v));else if(k=='half')v=Math.max(.5,v>=3?Math.round(v):Math.round(v*2)/2);
else if(k=='spoon'||k=='unit'){if((u=='g'||u=='ml')&&v>=50)v=Math.round(v/25)*25;else v=v>=3?Math.round(v):(v>=1?Math.round(v*2)/2:v)}
if(v>=10)return String(Math.round(v));
if(k=='cup'){var n=Math.round(v*3);if(Math.abs(v*3-n)<.06&&n%3){var w0=Math.floor(n/3);return (w0||'')+(n%3==1?'⅓':'⅔')}}
var q=Math.max(Math.round(v*4)/4,.25),w=Math.floor(q),f=Math.round((q-w)*100)/100,g={0.25:'¼',0.5:'½',0.75:'¾'}[f]||'';return (w||'')+g}
function num(t){var m=t.match(/\\d+(\\.\\d+)?/),v=m?parseFloat(m[0]):0,c=t.slice(-1),fr={'½':.5,'¼':.25,'¾':.75,'⅓':1/3,'⅔':2/3};return v+(fr[c]||0)}
function sing(rest,val){var T=val>1?PL:SG,parts=rest.split(/(\\s+)/),seen=0;
for(var i=0;i<parts.length&&seen<4;i++){var w=parts[i];if(!w.trim())continue;seen++;var bare=w.replace(/[(),]/g,'');
if(T[bare]){parts[i]=w.replace(bare,T[bare]);break}if(/^(tsp|tbsp|g|ml|inch)$/i.test(bare))break;if(!ADJ.test(bare.toLowerCase())&&!/^(tsp|tbsp|cup|cups|g|ml|inch|garlic|cardamom|curry|kidney)$/.test(bare.toLowerCase()))break}
return parts.join('')}
document.querySelectorAll('.serve-toggle button').forEach(function(btn){btn.addEventListener('click',function(){
var n=+btn.dataset.n,base=+document.querySelector('[data-base]').dataset.base,k=n/base;
document.querySelectorAll('.serve-toggle button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.n==n)});
document.querySelectorAll('.q').forEach(function(s){var kd=s.dataset.k,r=s.nextElementSibling,rest=r?r.dataset.r:'',A=s.dataset.a*k,B=s.dataset.b?s.dataset.b*k:null;
var unit=(rest.trim().split(/\\s+/)[0]||'').toLowerCase();
if(unit=='tbsp'&&A<1&&(B===null||B<1)){A*=3;if(B!==null)B*=3;rest=rest.replace('tbsp','tsp');unit='tsp'}
var t=F(A,kd,unit);if(B!==null){var h=F(B,kd,unit);if(h!=t)t+=s.dataset.sep+h}s.textContent=t;
if(r){var ps=t.split(/–| to /);r.textContent=sing(rest,num(ps[ps.length-1]))}});
document.querySelectorAll('.serves-n').forEach(function(e){e.textContent=n})})})})();
</script>"""
def step_html(text, base, target):
    """Step text with {amount ingredient} markers that rescale with the servings switch."""
    out, pos = [], 0
    for m in re.finditer(r"\{([^}]+)\}", text):
        out.append(html.escape(text[pos:m.start()]))
        out.append(f'<span class="ing-in">{ing_html(m.group(1), base, target)}</span>')
        pos = m.end()
    out.append(html.escape(text[pos:]))
    return "".join(out)
def step_plain(text, base, target):
    return re.sub(r"<[^>]+>", "", html.unescape(step_html(text, base, target)))
def with_tips(sub):
    """Sub-steps starting 'Tip:' attach to the step before them (not numbered, not a step)."""
    out = []
    for x in sub:
        if x.startswith("Tip:") and out:
            out[-1][1].append(x[4:].strip())
        else:
            out.append((x, []))
    return out
def tip_html(tips, base, target):
    return "".join(f'<span class="step-tip"><strong>Tip:</strong> {step_html(t, base, target)}</span>' for t in tips)
def method_of(r):
    """[(stage title, [sub-steps])]; old recipes without 'method' get one untitled stage."""
    return r.get("method") or [("", r["steps"])]
def _dlabel(d):
    from datetime import date as _d
    y, m, dd = map(int, d.split("-"))
    return _d(y, m, dd).strftime("%B %-d, %Y")
def unit_toggle():
    return ('<div class="unit-toggle" role="group" aria-label="Units"><span>Units</span>'
            '<button type="button" data-u="cups" aria-pressed="true">Cups</button>'
            '<button type="button" data-u="metric" aria-pressed="false">Metric</button></div>')
UNIT_JS = """<script>
(function(){
var ML={cup:250,cups:250,tbsp:15,tsp:5},metric=false;
function num(t){var fr={'½':.5,'¼':.25,'¾':.75,'⅓':1/3,'⅔':2/3},m=t.match(/\\d+(\\.\\d+)?/),v=m?parseFloat(m[0]):0,c=t.slice(-1);return v+(fr[c]||0)}
function ml(v){return v>=100?Math.round(v/25)*25:(v>=10?Math.round(v/5)*5:Math.round(v*4)/4)}
function apply(){document.querySelectorAll('.recipe-card .q').forEach(function(s){var r=s.nextElementSibling;if(!r)return;
 if(s.dataset.cups===undefined){s.dataset.cups=s.textContent;r.dataset.cupsr=r.textContent}
 if(!metric){s.textContent=s.dataset.cups;r.textContent=r.dataset.cupsr;return}
 var u=(r.dataset.cupsr.trim().split(/\\s+/)[0]||'').toLowerCase();if(!ML[u])return;
 var parts=s.dataset.cups.split(/\u2013| to /);s.textContent=parts.map(function(p){return ml(num(p.trim())*ML[u])}).join('\u2013');
 r.textContent=r.dataset.cupsr.replace(/^(\\s*)(cups?|tbsp|tsp)\\b/i,'$1ml')})}
document.querySelectorAll('.serve-toggle button').forEach(function(b){b.addEventListener('click',function(){
 document.querySelectorAll('.recipe-card .q').forEach(function(s){delete s.dataset.cups;var r=s.nextElementSibling;if(r)delete r.dataset.cupsr});
 if(metric)setTimeout(apply,0)})});
document.querySelectorAll('.unit-toggle button').forEach(function(b){b.addEventListener('click',function(){metric=b.dataset.u==='metric';
 document.querySelectorAll('.unit-toggle button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});apply()})});
})();
</script>"""
def serve_toggle():
    return ('<div class="serve-toggle" role="group" aria-label="Servings"><span>Servings</span>'
            '<button type="button" data-n="2" aria-pressed="false">2</button>'
            '<button type="button" data-n="4" aria-pressed="true">4</button></div>')

for r in RECIPES:
    _yield = r.get("yield")                      # e.g. "16 bars": fixed batch, no 2/4 servings switch
    _tgt = r["servings"] if _yield else 4
    _cz = r.get("cuisine", "Indian")
    _cr = r.get("creator")                       # creator-inspired recipe: credit them, keep the site as author
    ld = {"@context": "https://schema.org", "@type": "Recipe", "name": r["title"],
          "author": ({"@type": "Organization", "name": "Nurtured by Aanchal", "url": SITE + "/"} if r.get("source") == "researched" else {"@type": "Person", "name": "Aanchal Bathija", "url": SITE + "/about/"}), "description": r["summary"],
          "datePublished": iso(r), "dateModified": iso(r, "updated"),
          "recipeCuisine": _cz, "prepTime": mins(r["prep"]), "cookTime": mins(r["cook"]),
          "totalTime": mins(r["prep"] + r["cook"]), "recipeYield": _yield or "4 servings",
          "recipeIngredient": [ing_text(i, r["servings"], _tgt) for i in r["ingredients"]],
          "recipeCategory": r.get("cat", "Main course"),
          "keywords": ", ".join(k for k in dict.fromkeys([EXTRAS.get(r["slug"], {}).get("name", r["title"]), r.get("cat", ""), *(["Indian recipe", "South Asian"] if _cz in ("Indian", "South Indian") else [f"{_cz} recipe"]), *([f"{_cr['name'].split(' (')[0]} recipe", "Instagram recipe"] if _cr else ["weeknight dinner", "toddler friendly", "working mom recipes"])]) if k),
          "recipeInstructions": ([{"@type": "HowToSection", "name": t, "position": si, "itemListElement": [
                                      {"@type": "HowToStep", "position": i, "text": step_plain(x, r["servings"], _tgt), "url": f"{SITE}/recipes/{r['slug']}/#step-{si}-{i}"}
                                      for i, (x, _t) in enumerate(with_tips(sub), 1)]} for si, (t, sub) in enumerate(r["method"], 1)] if r.get("method") else
                                  [{"@type": "HowToStep", "position": i, "name": f"Step {i}", "text": s, "url": f"{SITE}/recipes/{r['slug']}/#recipe",
                                  **({"image": absurl(r["image"])} if r.get("image") else {})} for i, s in enumerate(r["steps"], 1)])}
    if r.get("image"):
        _im = absurl(r["image"])
        if "images.unsplash.com" in _im:    # Unsplash serves any crop: give Google 1:1, 4:3 and 16:9
            _b = _im.split("?")[0]
            ld["image"] = [f"{_b}?w={w}&h={h}&fit=crop&crop=entropy&q=80&auto=format" for w, h in ((1200, 1200), (1200, 900), (1200, 675))]
        else:
            ld["image"] = [_im]
    if r.get("reel") and not _cr:   # a creator's video is theirs, not ours: no VideoObject
        ld["video"] = {"@type": "VideoObject", "name": r["title"], "description": r["summary"], "embedUrl": r["reel"],
                       "contentUrl": r["reel"], "thumbnailUrl": [absurl(r["image"])] if r.get("image") else [], "uploadDate": r.get("date", "2026-11-24")}
    extra = f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
    base_n = r["servings"]
    ing = "".join(f"<li>{ing_html(i, base_n, _tgt)}</li>" for i in r["ingredients"])
    if r.get("method"):
        steps = "".join(f'<li><strong>{html.escape(t)}</strong><ol class="sub">' + "".join(f"<li>{step_html(x, r['servings'], _tgt)}{tip_html(tp, r['servings'], _tgt)}</li>" for x, tp in with_tips(sub)) + "</ol></li>" for t, sub in r["method"])
    else:
        steps = "".join(f"<li>{html.escape(s)}</li>" for s in r["steps"])
    story = "".join(f"<p>{p if '<a ' in p else html.escape(p)}</p>" for p in r.get("story", []))  # stories may carry source links
    reel = ig_embed(r["reel"], f"Watch @{html.escape(_cr['handle'])}'s video on Instagram" if _cr else "Watch the Reel") if r.get("reel") else ""
    aff = '<p class="note">This post has affiliate links. See the <a href="/disclosure/">disclosure</a>.</p>' if r.get("affiliate") else ""
    ing_count = len(r["ingredients"])
    x = EXTRAS.get(r["slug"], {})
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in x.get("faqs", [])]}
    if x.get("faqs"):
        extra += f'<script type="application/ld+json">{json.dumps(faq_ld)}</script>\n'
    subs = "".join(f"<tr><th>{html.escape(a)}</th><td>{html.escape(b)}</td></tr>" for a, b in x.get("subs", []))
    if r.get("method"):
        howto = "".join(
            f'<li class="stage"><h3><span class="hs-n">{si}</span>{html.escape(t)}</h3><ol class="sub">'
            + "".join(f'<li id="step-{si}-{i}"><span class="sub-n">{si}.{i}</span><p>{step_html(x, r["servings"], _tgt)}{tip_html(tp, r["servings"], _tgt)}</p></li>' for i, (x, tp) in enumerate(with_tips(sub), 1))
            + "</ol></li>" for si, (t, sub) in enumerate(r["method"], 1))
    else:
        howto = "".join(f'<li><span class="hs-n">{i}</span><p>{html.escape(st)}</p></li>' for i, st in enumerate(r["steps"], 1))
    tips = "".join(f"<li>{html.escape(t)}</li>" for t in x.get("tips", []))
    faqs = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in x.get("faqs", []))
    related = "".join(
        f'<a class="r-card" href="/recipes/{o["slug"]}/"><img src="{o["image"]}" alt="{html.escape(o["title"])}" loading="lazy"><span class="r-meta">{o["prep"] + o["cook"]} min</span><h3>{html.escape(o["title"])}</h3></a>'
        for o in [o for o in RECIPES if o["slug"] != r["slug"] and o.get("cat") == r.get("cat")][:3] or [o for o in RECIPES if o["slug"] != r["slug"]][:3])
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in [("about", "What is it"), ("tips", "Expert tips"), ("faqs", "FAQs"), ("ingredients", "Ingredients"), ("how", "How to make it")])
    _dates = f'Published <time datetime="{iso(r)[:10]}">{html.escape(r.get("date_label") or _dlabel(r["date"]))}</time>' + (
        f' · Updated <time datetime="{iso(r, "updated")[:10]}">{html.escape(r["updated_label"])}</time>' if r.get("updated") and r.get("updated_label") else "")
    _credit = (f'Inspired by <a href="{html.escape(_cr["profile"])}" rel="noopener">@{html.escape(_cr["handle"])}</a> · ' if _cr else "")
    _serves = f"Makes {html.escape(_yield)}" if _yield else "Serves 4 (switch to 2 in the card)"
    write(f'/recipes/{r["slug"]}/', head(r.get("seo_title") or r["title"], r["summary"], f'/recipes/{r["slug"]}/', extra + crumbs("Recipes", "/recipes/", r["title"], f'/recipes/{r["slug"]}/') + f'<meta property="og:image" content="{absurl(r["image"])}">\n')
          + header("/recipes/") + page_title(html.escape(r["title"]), html.escape(r["summary"])).replace('class="page-title"','class="page-title post-title"')
          + f"""<section><div class="wrap prose post rp">
    <p class="meta-line">{_credit}{"Researched recipe from Nurtured by Aanchal" if r.get("source") == "researched" else "By Aanchal Bathija"} · <a href="/recipes/{CAT_SLUG.get(r.get("cat",""), "")}/">{html.escape(r.get("cat",""))}</a> · {r["prep"] + r["cook"]} min · {_serves}<br>{_dates}</p>
    <p class="jump"><a class="btn" href="#recipe">Jump to recipe</a> <button class="btn btn-ghost-dark" onclick="window.print()">Print recipe</button></p>
    <figure class="post-img"><img src="{r["image"]}" alt="{html.escape(EXTRAS_NAME(r))}{': recipe title card' if r['image'].startswith('/images/recipes/') else (': photo of a similar dish' if _cr else ' (finished dish)')}">{f'<figcaption class="credit">{r["credit"]}</figcaption>' if r.get("credit") else ""}</figure>
    {aff}
    {_RX.toddler_box(r)}
    <nav class="rp-toc" aria-label="On this page"><strong>On this page</strong><ul>{toc}</ul></nav>
    <h2 id="about">What is {html.escape(x.get("name", r["title"]))}?</h2><p>{html.escape(x.get("about",""))}</p>
    <h2>{"About this recipe" if r.get("source") == "researched" else "About my recipe"}</h2>{story}{reel}
    <h2 id="tips">Expert tips</h2><ul class="tips">{tips}</ul>
    <h2 id="faqs">FAQs</h2><div class="faqs">{faqs}</div>
    {_RX.note_box(r)}
    <div class="recipe-card" id="recipe">
      <h2>{html.escape(r["title"])}</h2>
      <p class="rc-sum">{html.escape(r["summary"])}</p>
      <dl class="r-facts"><div><dt>Prep</dt><dd>{r["prep"]} min</dd></div><div><dt>Cook</dt><dd>{r["cook"]} min</dd></div><div><dt>Total</dt><dd>{r["prep"] + r["cook"]} min</dd></div>{f"<div><dt>Makes</dt><dd>{html.escape(_yield)}</dd></div>" if _yield else '<div><dt>Serves</dt><dd class="serves-n">4</dd></div>'}</dl>
      <div class="rc-tools" data-base="{base_n}">{"" if _yield else serve_toggle()}{unit_toggle()}</div>
      <h3 id="ingredients">Ingredients</h3><ul class="ing">{ing}</ul>
      <h3 id="how">Method</h3><ol class="howto{' staged' if r.get('method') else ''}">{_RX.highlight_step(howto, r)}</ol>
      {_RX.card_tools(r, SITE)}
      <p class="r-note">Made this? Tag <a href="{IG}" rel="noopener">@nurturedbyaanchal</a> on Instagram, I'd love to see it.</p>
      <button class="btn btn-ghost-dark print-btn" onclick="window.print()">Print recipe</button>
    </div>
    <h2>More recipes you'll like</h2>
  </div><div class="wrap"><div class="r-grid">{related}</div></div></section>
""" + DEALS_CTA + NEWS + footer(SERVE_JS + UNIT_JS + _RX.WAKE_JS))

# ================= NEWSLETTER (weekly web issues, added 2026-11-29) =================
from newsletter import ISSUES
from deals import BRANDS as _NL_BRANDS
def _nl_list(items, base):
    return "".join(f'<li><a href="{base}{o["slug"]}/">{html.escape(o["title"])}</a><br><small>{html.escape(o["summary"])}</small></li>' for o in items)
for iss in ISSUES:
    _b = [p for s_ in iss["blogs"] for p in POSTS if p["slug"] == s_]
    _n = [n for s_ in iss["news"] for n in NEWS_ITEMS if n["slug"] == s_]
    _r = [r for s_ in iss["recipes"] for r in RECIPES if r["slug"] == s_]
    _br = next((b for b in _NL_BRANDS if b["name"] == iss.get("brand")), None)
    brand_html = (f'<h2>A brand I love: {html.escape(_br["name"])}</h2><p>{html.escape(_br["why"] or _br["what"])}</p>'
                  f'<p><a class="btn btn-ghost-dark" href="/brands/">See all the brands I love</a></p>') if _br else ""
    note = "".join(f"<p>{html.escape(x)}</p>" for x in iss["note"])
    write(f'/newsletter/{iss["date"]}/', head(f'Weekly: {iss["date_label"]}', iss["summary"], f'/newsletter/{iss["date"]}/')
          + header("/news/") + page_title(html.escape(f'Weekly: {iss["date_label"]}'), html.escape(iss["summary"])).replace('class="page-title"','class="page-title post-title"')
          + f"""<section><div class="wrap prose post">
    {note}
    <h2>On the blog</h2><ul class="sources">{_nl_list(_b, "/blog/")}</ul>
    <h2>News for moms in B.C.</h2><ul class="sources">{_nl_list(_n, "/news/")}</ul>
    <h2>Two recipes to try</h2><ul class="sources">{_nl_list(_r, "/recipes/")}</ul>
    {brand_html}
  </div></section>
""" + NEWS + footer())
if ISSUES:
    _idx = "".join(f'<li><a href="/newsletter/{i["date"]}/">{html.escape(i["title"])}</a><br><small>{html.escape(i["summary"])}</small></li>' for i in ISSUES)
    write("/newsletter/", head("Weekly newsletter", "Every Sunday: the week's best posts, news for moms in B.C. and Canada, and two easy recipes from Nurtured by Aanchal.", "/newsletter/")
          + header("/news/") + page_title("Weekly newsletter", "The week's best posts, news and recipes, every Sunday.")
          + f"""<section><div class="wrap prose"><ul class="sources">{_idx}</ul></div></section>
""" + NEWS + footer())

# ================= CHILD CARE (Claude, Dec 22, 2026: see CLAUDE-CHANGES.md) =================
import childcare as _CC
CHILDCARE_PATHS = _CC.build_all(write, head, header, footer)

# ================= DOCTORS AND WALK-IN CLINICS (Claude, Dec 22, 2026: see CLAUDE-CHANGES.md) =================
import doctors as _DR
DOCTOR_PATHS = _DR.build_all(write, head, header, footer)

# ================= SITEMAP =================
paths = ["/", "/brands/", "/about/", "/recipes/", "/blog/", "/work-with-me/", "/contact/", "/terms/", "/disclosure/", "/privacy/"]
paths += ["/newsletter/"] + [f"/newsletter/{i['date']}/" for i in ISSUES]
paths += globals().get("SCHOOL_PATHS", [])
paths += CHILDCARE_PATHS + DOCTOR_PATHS
paths += [f"/recipes/{s}/" for _c, s in RECIPE_CATS] + [f"/recipes/{r['slug']}/" for r in RECIPES] + [f"/blog/{p['slug']}/" for p in POSTS] + [f"/news/{n['slug']}/" for n in NEWS_ITEMS if n['slug'] not in _NX.REDIRECTED] + [f"/news/{pg['slug']}/" for pg in PICKS] + _NX.PATHS + _BX.PATHS + _RX.PATHS
if ADSENSE:
    open("ads.txt", "w").write(f"google.com, {ADSENSE.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
with open("sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    _mod = {f"/blog/{x['slug']}/": iso(x, "updated") for x in POSTS}
    _mod.update({f"/news/{x['slug']}/": iso(x, "updated") for x in list(NEWS_ITEMS) + list(PICKS)})
    _mod.update({f"/recipes/{x['slug']}/": iso(x, "updated") for x in RECIPES if x.get("date")})
    for _c, _s in RECIPE_CATS:
        _mod[f"/recipes/{_s}/"] = max(iso(x, "updated") for x in RECIPES if x.get("cat") == _c)
    _mod.update(_NX.MOD); _mod.update(_BX.MOD); _mod.update(_RX.MOD); _mod.update(_CC.MOD); _mod.update(_DR.MOD)
    try:
        _mod.update(_SP.SCHOOL_MOD)
    except NameError:
        pass
    for p in paths:
        lm = f"<lastmod>{_mod[p]}</lastmod>" if p in _mod else ""
        f.write(f"  <url><loc>{SITE}{p}</loc>{lm}</url>\n")
    f.write("</urlset>\n")

# ---- news sitemap: made fresh on every build, so every publish (Publisher, Sunday workflow, Claude) updates it ----
# Google's rules: only NewsArticle stories published in the last 2 days, newest first, at most 1,000.
# Between builds older entries simply age out; an empty news sitemap is fine. Never hand-edit news-sitemap.xml.
from datetime import datetime, timedelta, timezone
now = datetime.now(timezone.utc)
recent = [n for n in NEWS_ITEMS if timedelta(0) <= now - datetime.fromisoformat(iso(n)) <= timedelta(hours=48) and n["slug"] not in _NX.REDIRECTED]
recent = sorted(recent, key=lambda n: datetime.fromisoformat(iso(n)), reverse=True)[:1000]
with open("news-sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n')
    for n in recent:
        f.write(f'  <url><loc>{SITE}/news/{n["slug"]}/</loc><news:news><news:publication><news:name>Nurtured by Aanchal</news:name>'
                f'<news:language>en</news:language></news:publication><news:publication_date>{iso(n)}</news:publication_date>'
                f'<news:title>{html.escape(n["title"])}</news:title></news:news></url>\n')
    f.write("</urlset>\n")

# ---- llms.txt: plain summary of the site for AI assistants ----
def _ll(items, base, n=12):
    return "\n".join(f'- [{x["title"]}]({SITE}{base}{x["slug"]}/): {x.get("summary", "")}'.rstrip(": ") for x in items[:n])
llms = f"""# Nurtured by Aanchal

> Nurtured by Aanchal is the website of Aanchal Bathija, a working mom in Vancouver, BC, Canada, raising a toddler while working full time in home insurance. She writes about motherhood, family life, fitness, South Asian home cooking, and news that matters to parents in B.C. and across Canada.

News stories sum up official announcements and recalls in plain words, with every original source linked. Product picks are research-based (not personal testing). Recipes are quick South Asian weeknight and toddler-friendly dishes; recipes built from research rather than her own kitchen are labelled as researched.

## Key pages
- [About Aanchal]({SITE}/about/): who she is, her story, her Reels and the brands she has worked with
- [Work with me]({SITE}/work-with-me/): brand partnerships: UGC videos, Reels, posts and newsletter mentions
- [Recipes]({SITE}/recipes/): all recipes
- [B.C. school rankings]({SITE}/schools/): search 1,238 B.C. elementary schools by name or address, with ratings and a map
- [Full B.C. school ranking]({SITE}/schools/bc-elementary-school-rankings-full-list/): every school in one list
- [Top schools in B.C.]({SITE}/schools/top-elementary-schools-bc/): top 10 public and independent schools
- [Home page: news for B.C. parents]({SITE}/): today's stories, recalls, key dates and things to do with kids
- [Brands I love]({SITE}/brands/): brands her family uses and brands she has worked with
- [Contact]({SITE}/contact/): {EMAIL}

## Latest news
{_ll([n for n in NEWS_ITEMS if n["slug"] not in _NX.REDIRECTED], "/news/")}

## Product picks
{_ll(PICKS, "/news/")}

## Blog
{_ll(POSTS, "/blog/")}

## Recipes
{_ll(RECIPES, "/recipes/", 30)}

## Elsewhere
- Instagram: {IG}
- YouTube: {YT}
- Threads: {THREADS}
"""
open("llms.txt", "w").write(llms)
with open("robots.txt", "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/news-sitemap.xml\n")
print("built", len(paths), "pages;", len(recent), "stories in news sitemap")
