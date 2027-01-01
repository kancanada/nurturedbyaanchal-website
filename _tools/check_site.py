"""Site check: enforces SITE-RULES.md. Run from the repo root after build.py:  python3 _tools/check_site.py
Exits 1 (and prints every problem) when a rule is broken. GitHub runs it on every push (.github/workflows/site-check.yml).
Added by Claude on Dec 20, 2026. See CLAUDE-CHANGES.md. No browser needed; qa.py (Playwright) still does the visual checks."""
import html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "_tools"))
os.chdir(ROOT)
problems, notes = [], []


def bad(msg):
    problems.append(msg)


def page(path):
    f = os.path.join(ROOT, path.strip("/"), "index.html") if not path.endswith((".xml", ".txt", ".md")) else os.path.join(ROOT, path.strip("/"))
    return open(f, encoding="utf-8").read() if os.path.isfile(f) else None


# ---------- 1. content rules (the buckets and required fields in SITE-RULES.md) ----------
from content import POSTS, RECIPES
from news import NEWS
import blog_extra as BX
import recipe_extra as RX

NEWS_TOPICS = ["Recalls", "Money and benefits", "Schools and child care", "Things to do", "Entertainment", "Health and safety", "Work and leave"]
RECIPE_CATS = ["Weeknight dinners", "Toddler meals", "Lunchbox", "Breakfast", "Weekend"]
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?[-+]\d{2}:\d{2}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
PLACEHOLDER = re.compile(r"\[NEEDS|\bTODO\b|lorem ipsum|\[insert", re.I)


def need(kind, item, fields):
    for f in fields:
        if not item.get(f):
            bad(f"{kind} {item.get('slug', '?')}: missing '{f}'")


seen = {}
for kind, items, fields in (("blog post", POSTS, ["slug", "title", "summary", "date", "date_label", "blocks"]),
                            ("news story", NEWS, ["slug", "title", "summary", "date", "date_label"]),
                            ("recipe", RECIPES, ["slug", "title", "summary", "date", "cat", "prep", "cook", "servings", "ingredients"])):
    for it in items:
        need(kind, it, fields)
        s = it.get("slug", "")
        if s and not SLUG.match(s):
            bad(f"{kind} {s}: slug must be lower-case words joined by hyphens")
        if (kind, s) in seen:
            bad(f"{kind} {s}: slug used twice")
        seen[(kind, s)] = 1
        if it.get("date") and not DATE.match(str(it["date"])):
            bad(f"{kind} {s}: date must look like 2026-12-20")
        if it.get("published") and isinstance(it["published"], str) and not ISO.match(it["published"]):
            bad(f"{kind} {s}: 'published' must be a full time like 2026-12-20T05:52:00-07:00")
        if PLACEHOLDER.search(json.dumps(it.get("blocks", "")) + json.dumps(it.get("story", "")) + it.get("title", "") + it.get("summary", "")):
            bad(f"{kind} {s}: leftover placeholder text ([NEEDS ...], TODO)")

for n in NEWS:
    if not n.get("blocks") and not n.get("layout"):
        bad(f"news story {n['slug']}: missing 'blocks'")
    if str(n.get("date", "")) >= "2026-12-21" and not n.get("published"):
        bad(f"news story {n['slug']}: missing 'published' (full publish time), required from Dec 21, 2026")
for p in POSTS:
    if not BX.topic_of(p):
        bad(f"blog post {p['slug']}: no topic. Add \"topic\": one of {[t for t, _ in BX.TOPICS]}")
for n in NEWS:
    if n.get("topic") and n["topic"] not in NEWS_TOPICS:
        bad(f"news story {n['slug']}: topic '{n['topic']}' is not one of {NEWS_TOPICS}")
for r in RECIPES:
    if r.get("cat") and r["cat"] not in RECIPE_CATS:
        bad(f"recipe {r['slug']}: cat '{r['cat']}' is not one of {RECIPE_CATS}")

# Vancouver time: B.C. is on UTC-7 all year since Nov 1, 2026 (and was on UTC-7 from March 8, 2026), so any time
# on or after 2026-03-08 must end in -07:00, never -08:00. (Added Dec 21, 2026.)
OFFSET = re.compile(r"(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}(?::\d{2})?-08:00")


def wrong_offsets(text):
    return sorted({m.group(0) for m in OFFSET.finditer(text) if m.group(1) >= "2026-03-08"})


for kind, items in (("blog post", POSTS), ("news story", NEWS), ("recipe", RECIPES)):
    for it in items:
        for k in ("published", "updated"):
            if isinstance(it.get(k), str) and wrong_offsets(it[k]):
                bad(f"{kind} {it.get('slug', '?')}: '{k}' {it[k]} must end in -07:00 (Vancouver is UTC-7 all year now)")

for fn, keys in (("recalls.json", ["date", "product", "brand", "reason", "category", "link"]), ("key_dates.json", ["date", "label", "source", "source_url"])):
    try:
        rows = json.load(open(os.path.join(ROOT, "_tools", fn), encoding="utf-8"))
        rows = rows if isinstance(rows, list) else rows.get("rows", rows.get("dates", []))
        for i, row in enumerate(rows):
            miss = [k for k in keys if k not in row]
            if miss:
                bad(f"_tools/{fn} row {i + 1}: missing {miss}")
    except Exception as e:
        bad(f"_tools/{fn}: can't be read ({e})")

# ---------- 2. pages and features that must stay ----------
MUST = {
    "/": ["Do you have any of these at home?", "Dates to know", 'class="nx-find"', '>News<span', '>For moms<span', '>B.C. directories<span', 'href="/news/entertainment/"', 'href="/news/things-to-do/"', 'href="/work-with-me/"', 'href="/schools/"', 'href="/childcare/"', 'href="/doctors/"'], "/schools/": ['id="srA"', 'id="shHits"', 'id="srMap"', 'id="all-cities"', 'school-words.js', 'schools.css'], "/schools/top-elementary-schools-bc/": ["Top 10 public elementary schools", "Questions parents ask"],
    "/schools/bc-elementary-school-rankings-full-list/": ["Alderson Elementary", "full list"], "/schools/compare/": ['id="cmpQ"'], "/schools/how-ratings-work/": [], "/schools/guides/kindergarten-registration-bc/": [],
    "/schools/vancouver/": [], "/news/": ['http-equiv="refresh" content="0; url=/"'], "/news/recalls/": ['id="tracker"'],
    "/news/key-dates/": [], "/news/entertainment/": [], "/news/this-weekend-vancouver-kids/": [], "/news/canada-child-benefit-payment-dates/": [],
    "/blog/": ["Start here", 'id="bQ"'], "/recipes/": ['class="r-filters"', 'id="rQ"'], "/recipes/meal-plan/": [],
    "/about/": ['id="story"', 'id="reels"', 'id="brands"', 'id="site"', 'id="contact"'], "/contact/": [], "/terms/": ['id="liability"', 'id="takedown"'], "/privacy/": ['id="rights"'], "/disclosure/": [], "/news/how-we-report/": ['id="corrections"'], "/work-with-me/": [], "/brands/": [],
}
MUST.update({f"/blog/topic/{t}/": [] for t, _ in BX.TOPICS})
MUST.update({f"/recipes/{s}/": [] for s, *_ in RX.COLLECTIONS})
for path, marks in MUST.items():
    t = page(path)
    if t is None:
        bad(f"page {path} is missing")
        continue
    for m in marks:
        if m not in t:
            bad(f"page {path}: lost '{m}'")
# The top story on the home page (the news page; /news/ sends people to it) must have gone out today or yesterday, Vancouver time (Anuj, Dec 30, 2026: "Dont show stale content on top").
# No story at the top is fine: after a quiet spell the build leaves it out and Dates to know comes first. See pick_lead() in news_hub.py.
from datetime import datetime, timedelta, timezone
_today = datetime.now(timezone(timedelta(hours=-7))).date()
_hub = page("/") or ""
_lead = re.search(r'<a class="nx-lead[^>]*href="([^"]*)".*?</a>', _hub, re.S)
if _lead:
    _t = re.search(r'<time datetime="(\d{4}-\d{2}-\d{2})', _lead.group(0))
    if not _t or _t.group(1) not in (str(_today), str(_today - timedelta(days=1))):
        bad(f"the home page leads with an old story: {_lead.group(1)} ({_t.group(1) if _t else 'no date'}). It must be from today or yesterday. Run build.py again; never change a story's date to fix this")
    if "data-lead-guard" not in _hub:
        bad("the home page lost the script that takes an old top story down between builds (LEAD_GUARD in news_hub.py)")
for n in NEWS:
    if "lead_on" in n:
        bad(f"news story {n['slug']}: 'lead_on' is retired. Nothing can be pinned to the top of the news")
    if n.get("published") and str(n["published"])[:10] != str(n.get("date")):
        bad(f"news story {n['slug']}: 'published' and 'date' are different days. Keep the day it first went out")
for f in ("CLAUDE-CHANGES.md", "SITE-RULES.md", "CNAME", "404.html", "robots.txt", "ads.txt", "data/blog-search.json", "data/bc-schools-fsa.json"):
    if not os.path.isfile(os.path.join(ROOT, f)):
        bad(f"file {f} is missing")

# Cookies (Anuj, Jan 1, 2027: "Add both"): no page may load a tracker, ad code or a social embed by itself. Only assets/consent.js
# may, after the reader presses Accept or opens one post. Every page needs that file and the "Cookie choices" button in the footer.
_TRACKER = re.compile(r"""<(?:script|iframe|img|link)\b[^>]*?\b(?:src|href)=["'](?:https?:)?//[^"'/]*(?:googletagmanager|google-analytics|googlesyndication|doubleclick|googleadservices|instagram|youtube|youtube-nocookie|facebook|tiktok|clarity|hotjar|cloudflareinsights|pinimg|pinterest|twitter|x|vimeo)\.(?:com|net|ms)[/"']""", re.I)
for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if not d.startswith((".", "_")) and d != "drafts"]
    for f in files:
        if not f.endswith(".html"):
            continue
        t = open(os.path.join(root, f), encoding="utf-8").read(); rel = os.path.relpath(os.path.join(root, f), ROOT)
        m = _TRACKER.search(t)
        if m:
            bad(f"{rel}: loads {m.group(0)[:140]} before the reader has agreed. Move it into assets/consent.js")
        if 'class="site-footer"' in t and ('src="/assets/consent.js' not in t or "data-cookie-choices" not in t):
            bad(f"{rel}: lost the cookie bar (assets/consent.js in head()) or the Cookie choices button (footer())")

# The site is not an Amazon Associate any more (Anuj, Jan 1, 2027: "no longer needed. we arnt an associate anymore").
for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if not d.startswith((".", "_"))]
    for f in files:
        if f.endswith(".html") and re.search(r"Amazon Associate|Amazon(\.ca)? affiliate", open(os.path.join(root, f), encoding="utf-8").read()):
            bad(f"{os.path.relpath(os.path.join(root, f), ROOT)}: says the site is an Amazon Associate. It isn't any more")

# Jan 1, 2027: the font is hosted here, and no page links to or loads from the old Amazon program.
for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if not d.startswith((".", "_"))]
    for f in files:
        if f.endswith(".html"):
            m = re.search(r"fonts\.(googleapis|gstatic)\.com|media-amazon\.com|https://(link\.amazon|amzn\.to)/", open(os.path.join(root, f), encoding="utf-8").read())
            if m: bad(f"{os.path.relpath(os.path.join(root, f), ROOT)}: uses {m.group(0)}. The font lives in assets/fonts/, and Amazon links and photos are no longer used")

# every item has its own page
for p in POSTS:
    if page(f"/blog/{p['slug']}/") is None: bad(f"blog post {p['slug']}: page not built (run build.py)")
for r in RECIPES:
    if page(f"/recipes/{r['slug']}/") is None: bad(f"recipe {r['slug']}: page not built (run build.py)")
for n in NEWS:
    if page(f"/news/{n['slug']}/") is None: bad(f"news story {n['slug']}: page not built (run build.py)")

# ---------- 3. sitemap complete ----------
sm = page("/sitemap.xml") or ""
locs = set(re.findall(r"<loc>https://nurturedbyaanchal\.com(/[^<]*)</loc>", sm))
redirected = set()
for n in NEWS:
    t = page(f"/news/{n['slug']}/") or ""
    if 'http-equiv="refresh"' in t:
        redirected.add(f"/news/{n['slug']}/")
want = ([f"/blog/{p['slug']}/" for p in POSTS] + [f"/recipes/{r['slug']}/" for r in RECIPES]
        + [f"/news/{n['slug']}/" for n in NEWS if f"/news/{n['slug']}/" not in redirected]
        + [p for p in MUST if p != "/" and p not in ("/privacy/", "/disclosure/", "/news/")])
for u in want:
    if 'name="robots" content="noindex' in (page(u) or ""):
        continue
    if u not in locs:
        bad(f"sitemap.xml is missing {u}")
for u in redirected & locs:
    bad(f"sitemap.xml lists {u}, which is now a redirect")

# ---------- 3b. news sitemap (Google News rules) ----------
ns = page("/news-sitemap.xml")
if ns is None:
    bad("news-sitemap.xml is missing (build.py makes it)")
else:
    import xml.etree.ElementTree as ET
    try:
        NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "n": "http://www.google.com/schemas/sitemap-news/0.9"}
        urls = ET.fromstring(ns.encode("utf-8")).findall("s:url", NS)
        if len(urls) > 1000:
            bad(f"news-sitemap.xml has {len(urls)} stories; Google allows 1,000")
        for u in urls:
            loc = (u.findtext("s:loc", "", NS) or "").replace("https://nurturedbyaanchal.com", "")
            date = u.findtext("n:news/n:publication_date", "", NS) or ""
            if not loc.startswith("/news/") or not u.findtext("n:news/n:title", "", NS) or not u.findtext("n:news/n:publication/n:name", "", NS):
                bad(f"news-sitemap.xml: entry {loc or '?'} is missing its link, title or publication name")
                continue
            t = page(loc) or ""
            if not t:
                bad(f"news-sitemap.xml lists {loc}, which has no built page")
            elif '"NewsArticle"' not in t:
                bad(f"news-sitemap.xml lists {loc}, which isn't marked up as a NewsArticle")
            elif loc in redirected:
                bad(f"news-sitemap.xml lists {loc}, which is now a redirect")
            elif f'"datePublished": "{date}"' not in t:
                bad(f"news-sitemap.xml: {loc} date {date} doesn't match the story's datePublished")
            if not ISO.match(date):
                bad(f"news-sitemap.xml: {loc} has a bad publication date '{date}'")
    except ET.ParseError as e:
        bad(f"news-sitemap.xml isn't valid XML ({e})")
for f in ("sitemap.xml", "news-sitemap.xml"):
    w = wrong_offsets(page("/" + f) or "")
    if w:
        bad(f"{f} has times ending in -08:00 (Vancouver is UTC-7 all year now), e.g. {w[0]}. Fix the source and rebuild")

# ---------- 4. every built page: one H1, title, description, internal links, JSON-LD ----------
def exists(p):
    p = p.split("#")[0].split("?")[0]
    if not p or p == "/": return True
    f = os.path.join(ROOT, p.lstrip("/"))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f, "index.html"))


n_pages = 0
for d, dirs, fs in os.walk(ROOT):
    rel = os.path.relpath(d, ROOT)
    dirs[:] = [x for x in dirs if not x.startswith((".", "_"))]
    if "index.html" not in fs:
        continue
    url = "/" if rel == "." else f"/{rel}/"
    t = open(os.path.join(d, "index.html"), encoding="utf-8").read()
    if 'http-equiv="refresh"' in t or 'name="robots" content="noindex' in t:
        continue
    n_pages += 1
    if len(re.findall(r"<h1[\s>]", t)) != 1: bad(f"{url}: must have exactly one H1")
    m = re.search(r"<title>(.*?)</title>", t, re.S)
    if not m or not m.group(1).strip(): bad(f"{url}: no <title>")
    m = re.search(r'<meta name="description" content="([^"]*)"', t)
    if not m or not m.group(1).strip(): bad(f"{url}: no meta description")
    elif len(html.unescape(m.group(1))) > 160: notes.append(f"{url}: description over 160 characters")
    body = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    for h in set(re.findall(r'href="(/[^"]*)"', body)):
        if not h.startswith("//") and not exists(html.unescape(h)):
            bad(f"{url}: broken link {h}")
    for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(j)
        except Exception as e:
            bad(f"{url}: broken JSON-LD ({str(e)[:50]})")
    w = wrong_offsets(" ".join(re.findall(r'<script type="application/ld\+json">.*?</script>|<meta [^>]*_time"[^>]*>|<time [^>]*>', t, re.S)))
    if w:
        bad(f"{url}: time {w[0]} ends in -08:00; Vancouver is UTC-7 all year now (fix the source file and rebuild)")

print(f"Site check: {n_pages} pages, {len(POSTS)} blog posts, {len(NEWS)} news stories, {len(RECIPES)} recipes.")
for x in notes[:15]:
    print("note:", x)
if problems:
    print(f"\nFAIL: {len(problems)} problem(s). See SITE-RULES.md.")
    for x in problems[:200]:
        print(" -", x)
    sys.exit(1)
print("PASS")
