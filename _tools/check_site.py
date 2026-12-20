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

NEWS_TOPICS = ["Recalls", "Money and benefits", "Schools and child care", "Things to do", "Health and safety", "Work and leave"]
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
            bad(f"{kind} {s}: 'published' must be a full time like 2026-12-20T05:52:00-08:00")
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
    "/": [], "/schools/": ['id="srA"', 'Find my schools', 'id="srQ"', 'id="srMap"', 'school-words.js', "Top 10 public elementary schools", "Questions parents ask"],
    "/schools/compare/": ['id="cmpQ"'], "/schools/how-ratings-work/": [], "/schools/guides/kindergarten-registration-bc/": [],
    "/schools/vancouver/": [], "/news/": ["Recalls to check", "This week"], "/news/recalls/": ['id="tracker"'],
    "/news/key-dates/": [], "/news/this-weekend-vancouver-kids/": [], "/news/canada-child-benefit-payment-dates/": [],
    "/blog/": ["Start here", 'id="bQ"'], "/recipes/": ['class="r-filters"', 'id="rQ"'], "/recipes/meal-plan/": [],
    "/about/": [], "/contact/": [], "/privacy/": [], "/disclosure/": [], "/work-with-me/": [], "/brands/": [],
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
for f in ("CLAUDE-CHANGES.md", "SITE-RULES.md", "CNAME", "404.html", "robots.txt", "ads.txt", "data/blog-search.json", "data/bc-schools-fsa.json"):
    if not os.path.isfile(os.path.join(ROOT, f)):
        bad(f"file {f} is missing")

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
        + [p for p in MUST if p != "/" and p not in ("/privacy/", "/disclosure/")])
for u in want:
    if 'name="robots" content="noindex' in (page(u) or ""):
        continue
    if u not in locs:
        bad(f"sitemap.xml is missing {u}")
for u in redirected & locs:
    bad(f"sitemap.xml lists {u}, which is now a redirect")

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

print(f"Site check: {n_pages} pages, {len(POSTS)} blog posts, {len(NEWS)} news stories, {len(RECIPES)} recipes.")
for x in notes[:15]:
    print("note:", x)
if problems:
    print(f"\nFAIL: {len(problems)} problem(s). See SITE-RULES.md.")
    for x in problems[:200]:
        print(" -", x)
    sys.exit(1)
print("PASS")
