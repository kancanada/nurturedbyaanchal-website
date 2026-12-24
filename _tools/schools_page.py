import re
"""Interactive B.C. school rankings page (layout 'schools' in news.py).
Data: /data/bc-schools-fsa.json, built by _tools/schools_data.py from B.C. open data (FSA + school locations)."""
import html, json, os, re
from pathlib import Path

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "bc-schools-fsa.json")))
META, SCHOOLS = DATA["meta"], DATA["schools"]
import sys as _sys; _sys.path.insert(0, os.path.dirname(__file__))
import school_rules as RULES
_EP = os.path.join(ROOT, "data", "school-enrolment.json")
ENROL = json.load(open(_EP)) if os.path.exists(_EP) else {"meta": {}, "schools": {}}
EN = ENROL["schools"]
RULES.apply(SCHOOLS, EN)
# Tidy names cut short or abbreviated in the government list. Display only: slugs (and so every URL) stay the same.
NAME_FIX = {"Cousteau L'ecole Francaise Interna'le": "Cousteau L'École Française Internationale",
            "Ascend Online Distributed Learning Prg.": "Ascend Online Distributed Learning Program",
            "Langley Fundamental Middle/Secondary Sch": "Langley Fundamental Middle/Secondary School"}
def tidy_name(n):
    n = NAME_FIX.get(n, n)
    n = re.sub(r"\bElem-Jr Secondary\b", "Elementary-Junior Secondary", n)
    n = re.sub(r"\bElem-Secondary\b", "Elementary-Secondary", n)
    n = re.sub(r"\bElem School Of The Arts\b", "Elementary School of the Arts", n)
    n = re.sub(r"^Ecole\b", "École", n)
    return n
for _s in SCHOOLS:
    _s["n"] = tidy_name(_s["n"])
_yl = lambda y: f"{y[:4]}-{y[7:]}"                 # "2023/2024" -> "2023-24"
BASIS = f"Based on FSA results from {_yl(META['rankyears'][0])} to {_yl(META['last'])}"
WORDS_NOTE = "We describe each school by how its students did on the provincial reading and math tests compared with the B.C. average, over three school years: well above, above, about, below or well below. Schools where fewer than 20 students wrote the tests show as too few to compare."
RATING_NOTE = "Rating out of 10, compared with every B.C. school. Several schools can share a 10."
SMALL_NOTE = "Small sample: fewer than 20 students wrote the tests, so results can swing a lot from year to year. Kept out of top lists."


def md(t, n=155):
    """Meta description that ends cleanly (whole sentence or clause) under about n characters."""
    t = " ".join(t.split())
    if len(t) <= n:
        return t
    cut = t[:n]
    for sep in (". ", "; ", ", "):
        i = cut.rfind(sep)
        if i > n * 0.55:
            return cut[:i].rstrip(",;") + "."
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + "."


def tags(s):
    out = []
    if s.get("ol"): out.append('<span class="sr-tag">Online school</span>')
    if s.get("k12"): out.append('<span class="sr-tag">Includes secondary grades</span>')
    if s["ex"] < RULES.SMALL: out.append(f'<span class="sr-tag">Small sample: {s["ex"]} tested</span>')
    return "".join(out)
METRO = ["Vancouver", "Burnaby", "Surrey", "Richmond", "Coquitlam", "North Vancouver", "West Vancouver", "New Westminster",
         "Port Coquitlam", "Port Moody", "Delta", "Langley", "White Rock", "Maple Ridge", "Pitt Meadows"]
LIST_CITIES = ["Vancouver", "Burnaby", "Richmond", "Surrey", "Coquitlam", "North Vancouver", "West Vancouver", "New Westminster",
               "Port Moody", "Port Coquitlam", "Delta", "Langley"]
YEAR = META["last"].replace("/", "-")          # 2025-2026
TESTED = f'fall {META["last"][:4]}'             # FSA is written Oct-Nov


def sgn(v):
    v = round(v)
    return f"+{v}" if v > 0 else str(v).replace("-", "−")


def pub_label(s):
    return "Independent" if s["t"] == "I" else "Public"


def rt(s):
    return f'{s["rt"]:.1f}'


def name_cell(s, sub=""):
    return (f'<td><a href="/schools/{s["slug"]}/" data-open="{s["id"]}">{html.escape(s["n"])}</a>'
            f'<span class="sr-sub">{pub_label(s)}{sub}</span></td>')


def top_metro(n=20):
    lst = [s for s in SCHOOLS if s["c"] in METRO and RULES.top_ok(s)][:n]
    rows = "".join(f'<tr><td class="sr-rk">{i}</td>{name_cell(s)}<td>{html.escape(s["c"])}</td><td class="sr-num"><b>{rt(s)}</b></td></tr>'
                   for i, s in enumerate(lst, 1))
    return (f'<div class="sr-table-wrap"><table class="sr-table sr-simple"><thead><tr><th scope="col">Rank</th><th scope="col">School</th>'
            f'<th scope="col">City</th><th scope="col">Rating</th></tr></thead><tbody>{rows}</tbody></table></div>')


def city_table(lst, n=None, rank="cr"):
    rows = "".join(f'<tr><td class="sr-rk">{s[rank]}</td>{name_cell(s, " · French immersion" if s["fi"] else "")[:-5]}{" " + tags(s) if tags(s) else ""}</td>'
                   f'<td class="sr-num">{s["r"]}/{META["n"]:,}</td><td class="sr-num"><b>{rt(s)}</b></td></tr>' for s in (lst[:n] if n else lst))
    return (f'<div class="sr-table-wrap"><table class="sr-table sr-simple"><thead><tr><th scope="col">Rank</th><th scope="col">School</th>'
            f'<th scope="col">Rank in B.C.</th><th scope="col">Rating</th></tr></thead><tbody>{rows}</tbody></table></div>')


def city_lists():
    out = []
    for c in LIST_CITIES:
        allc = [s for s in SCHOOLS if s["c"] == c and not s["ol"]]
        lst = [s for s in allc if RULES.top_ok(s)]
        if not lst:
            continue
        out.append(f'<h3 class="sr-cityh" id="city-{slug(c)}">Top 15 in {c}</h3>' + city_table(lst, 15)
                   + f'<p class="sr-all"><a href="/schools/{slug(c)}/">See all {len(allc)} {c} schools</a></p>')
    return "".join(out)


def counts():
    m = [s for s in SCHOOLS if s["c"] in METRO]
    return len(SCHOOLS), len(m), len([s for s in SCHOOLS if s["c"] == "Vancouver"])


FAQ = [
    ("Is there a Vancouver school ranking, or is it for all of B.C.?",
     "The ranking most parents mean is the Fraser Institute's <em>Report Card on British Columbia's Elementary Schools</em>. It covers the whole province, not just Vancouver: the 2026 edition ranks 1,032 public and independent elementary schools. Local news then pulls out the Vancouver schools. The tool on this page also covers all of B.C., and you can narrow it to Vancouver or any other city."),
    ("Where does this data come from?",
     "From the B.C. Ministry of Education and Child Care's Foundation Skills Assessment (FSA) results, published as open data. Every year, Grade 4 and Grade 7 students in public and provincially funded independent schools write the FSA in literacy and numeracy. The Fraser Institute's report card is built from the same FSA results."),
    ("How is this different from the Fraser Institute ranking?",
     "We use only the government's published averages and show our math: how far each school's average FSA score sits above or below the B.C. average, over the last three school years. We don't copy or recreate the Fraser rating out of 10. You can also filter by city, French immersion and distance from you, compare schools side by side, and see how many students actually wrote the test."),
    ("Are there high school rankings in B.C.?",
     "Not from the Fraser Institute right now. In a September 2024 commentary, the Institute said it would stop publishing its B.C. secondary school report card unless the province brings back course exams, after B.C. replaced its Grade 10 and 12 exams with literacy and numeracy assessments that don't count toward marks."),
    ("Why do some schools show low participation?",
     "Not every student writes the FSA, and in some schools many don't. When fewer students write, a school's average tells you less about the whole school. That's why every school in our tool shows the share of expected students who wrote it."),
    ("When is kindergarten registration for September 2027 in Vancouver?",
     "The Vancouver School Board's priority registration runs from November 1, 2026 to January 31, 2027, at your catchment school first. Families apply to district choice programs after that. Coquitlam (SD43) lists February 2 to 5, 2027. Other districts set their own dates, so check your district's site."),
]

SOURCES = [
    ("B.C. Data Catalogue: BC Schools, Foundation Skills Assessment (FSA)", "https://catalogue.data.gov.bc.ca/dataset/bc-schools-foundation-skills-assessment-fsa-"),
    ("B.C. Data Catalogue: BC Schools, K-12 with Francophone Indicators (school locations)", "https://catalogue.data.gov.bc.ca/dataset/95da1091-7e8c-4aa6-9c1b-5ab159ea7b42"),
    ("Government of B.C.: Foundation Skills Assessment", "https://www2.gov.bc.ca/gov/content/education-training/k-12/administration/program-management/assessment/foundation-skills-assessment"),
    ("Fraser Institute: Report Card on British Columbia's Elementary Schools 2026", "https://www.fraserinstitute.org/studies/report-card-british-columbias-elementary-schools-2026"),
    ("Fraser Institute: B.C. government's changes to student testing deprive parents of high school rankings (Sept. 2024)", "https://www.fraserinstitute.org/commentary/bc-governments-changes-to-student-testing-deprive-parents-of-high-school-rankings"),
    ("Vancouver School Board: Priority kindergarten registration", "https://www.vsb.bc.ca/page/5195"),
    ("Coquitlam School District (SD43): Kindergarten registration", "https://sd43.bc.ca/kindergarten-registration"),
]


def page(n):
    total, metro, van = counts()
    yr = NEXT
    prov = META["prov"]
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in FAQ)
    return f"""<article class="sr">
<header class="sr-hero"><img src="{n['image']}" alt="{html.escape(n['image_alt'])}" fetchpriority="high"><div class="sr-hero-txt">
  <p class="sr-kicker">B.C. school rankings {yr}</p><h1>{html.escape(n['title'])}</h1>
  <p class="sr-by">By <a href="/about/" rel="author">Aanchal Bathija</a> · Updated {n['date_label']} · Data: B.C. Ministry of Education, {META['last']}</p></div>
  <p class="sr-credit">{n['credit']}</p></header>
<div class="wrap sr-wrap">
<p class="sr-lede">Every B.C. elementary school, ranked, with a <strong>rating out of 10</strong>. The ratings come from the province's own Grade 4 and 7 reading and math tests (the FSA), averaged over the last three school years. {BASIS}. {RATING_NOTE}</p>
<p class="sr-jump">Jump to: {" · ".join(f'<a href="#city-{slug(c)}">{c}</a>' for c in LIST_CITIES)} · <a href="/schools/">Search any school</a></p>

<h2 id="top">Top 20 elementary schools in Greater Vancouver, {yr}</h2>
{top_metro()}

{remind_html("your city")}
<h2 id="cities">Rankings by city</h2>
{city_lists()}

<h2 id="search">Search any school in B.C.</h2>
<p><a class="btn" href="/schools/">Search all {META["n"]:,} schools</a> by name or your address, with a map, filters and side-by-side comparison.</p>

<h2 id="how">How the rating works</h2>
<p>Every year, Grade 4 and Grade 7 students in B.C. write the province's Foundation Skills Assessment (FSA) in reading and math. We compared each school's average score with the B.C. average over the last three years, ranked all {total:,} schools, and turned the rank into a rating out of 10, compared with every B.C. school: 5 is the middle, 0 is the bottom, and several schools can share a 10. Online schools aren't ranked within cities, and schools where fewer than 20 students wrote are kept out of the top lists. Tap any school to see its actual test scores.</p>
<h2 id="limits">What test scores can't tell you</h2>
<p>The FSA measures reading, writing and math in two grades. It doesn't measure teaching quality, kindness, play, arts, sports or how a school supports kids who need extra help. Schools serving families with fewer resources, or many students learning English, can be doing great work that a single average won't show. Use these numbers as a starting point, then visit the school, talk to parents there, and ask how they support kids like yours.</p>

<h2 id="kindergarten">Kindergarten registration for September 2027</h2>
<p>In Vancouver, priority registration runs from <strong>November 1, 2026 to January 31, 2027</strong>. You register at your catchment school first, then apply to district choice programs. The <a href="https://www.vsb.bc.ca/page/5195" rel="noopener">Vancouver School Board</a> identified 14 elementary schools as full for 2026-27, and will name full schools for 2027-28 on January 31, 2027. Schools on this year's list are marked in the tool.</p>
<p>In Coquitlam, <a href="https://sd43.bc.ca/kindergarten-registration" rel="noopener">SD43</a> lists kindergarten registration for September 2027 as February 2 to 5, 2027. Other districts set their own dates: <a href="/schools/kindergarten-registration/">kindergarten registration in every B.C. district</a>.</p>

<h2 id="faq">Questions parents ask</h2>
<div class="sr-faq">{faq}</div>

<div class="ask"><h3>Choosing a school this year?</h3><p>Tell me which neighbourhoods you're deciding between, and what matters most to your family. I read every message.</p>
  <p><a class="btn" href="https://www.instagram.com/nurturedbyaanchal/" target="_blank" rel="noopener">Follow me on Instagram</a></p></div>

<h2>Sources</h2>
<ul class="sources">{"".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(l)}</a></li>' for l, u in SOURCES)}</ul>
<p><small>Contains information licensed under the Open Government Licence – British Columbia. Calculations, rankings and any errors are ours, not the Ministry's. This page isn't affiliated with the Fraser Institute.</small></p>
</div></article>
"""


def pre_cards(n=25):
    """Same markup as card() in assets/schools.js, so the list is there before the script runs (no layout shift)."""
    out = []
    for s in sorted(SCHOOLS, key=lambda x: (not RULES.top_ok(x), -x["s"]))[:n]:
        k = RULES.verdict(s)
        fl = []
        if s["fi"]: fl.append('<span class="sr-tag">French immersion</span>')
        if s["full"]: fl.append('<span class="sr-tag warn">Full 2026-27</span>')
        if s["ol"]: fl.append('<span class="sr-tag">Online school</span>')
        if s["k12"]: fl.append('<span class="sr-tag">Includes secondary grades</span>')
        if s["p"] is not None and s["p"] < RULES.LOW_TURNOUT: fl.append('<span class="sr-tag">Fewer students wrote</span>')
        out.append(f'<li class="sr-card" id="school-{s["id"]}"><button type="button" class="sr-head" aria-expanded="false" data-id="{s["id"]}">'
                   f'<span class="sr-main"><span class="sr-name">{html.escape(s["n"])}</span><span class="sr-v v-{k}">{RULES.CHIP[k]}</span>'
                   f'<span class="sr-meta">{"Independent" if s["t"] == "I" else "Public"} · {"Online · " if s["ol"] else ""}{html.escape(s["c"])}</span>'
                   f'{("<span class=sr-meta2>" + "".join(fl) + "</span>") if fl else ""}</span>'
                   f'<span class="sr-chev" aria-hidden="true"></span></button></li>')
    return "".join(out)


def _mt(*parts):
    return f"{os.path.getmtime(os.path.join(ROOT, *parts)):.0f}"


def tool_html(under_search=""):
    """The schools hub tool: address first; the map, filters and full list fold behind "See all schools and filters"."""
    m = "".join(f'<option value="{html.escape(c)}">{html.escape(c)}</option>' for c in METRO if c in BYCITY)
    rest = "".join(f'<option value="{html.escape(c)}">{html.escape(c)}</option>' for c in sorted(CITY_PAGES) if c not in METRO)
    cities = (f'<option value="">All of B.C.</option><option value="metro">All Metro Vancouver</option><optgroup label="Metro Vancouver">{m}</optgroup>'
              f'<optgroup label="All cities A to Z">{rest}</optgroup><option value="online">Online schools</option>')
    reg = {str(k): " ".join(v[1]) for k, v in REG.items()}
    legend = "".join(f'<span><i class="v-{k}"></i>{RULES.CHIP[k]}</span>' for k in ("wa", "a", "av", "b", "wb", "few"))
    return f"""<section class="sr-tool" id="tool" aria-label="Find a good elementary school near home">
  <form class="sr-addr" id="srAForm" role="search"><label for="srA" class="sr-lab">Your home address</label>
    <div class="sr-addr-row"><input id="srA" type="search" placeholder="e.g. 2550 W 10th Ave, Vancouver" autocomplete="street-address" enterkeyhint="search"><button type="submit" class="btn">Find my schools</button></div></form>
  <p class="sr-amsg" id="srAMsg" aria-live="polite" hidden></p>
  <p class="sr-alinks"><button type="button" class="sr-link" id="srNear">Use my location</button><a href="#srAll" id="srByName">Search a school by name</a></p>
  <p class="sr-anote">We'll show your catchment school (Vancouver and Surrey), good schools near you, and how to get in.</p>{under_search}
  <div class="sr-answer" id="srCatch" aria-live="polite" hidden></div>
  <button type="button" class="sr-allbtn" id="srAllBtn" aria-expanded="false" aria-controls="srAll">See all schools and filters</button>
  <div id="srAll" hidden>
  <div class="sr-controls">
    <form class="sr-search" id="srForm" role="search"><label for="srQ" class="sr-lab">School name</label><input id="srQ" type="search" placeholder="e.g. Sperling" autocomplete="off" enterkeyhint="search"></form>
    <div class="sr-row">
      <label><span class="sr-vh">City</span><select id="srCity">{cities}</select></label>
      <label><span class="sr-vh">Sort</span><select id="srSort"><option value="s">Best results first</option><option value="near" disabled>Nearest to you</option><option value="n">A to Z</option></select></label>
    </div>
    <div class="sr-chips" role="group" aria-label="Filters">
      <button type="button" class="sr-chip" data-f="P" aria-pressed="false">Public</button>
      <button type="button" class="sr-chip" data-f="I" aria-pressed="false">Independent</button>
      <button type="button" class="sr-chip" data-f="fi" aria-pressed="false">French immersion</button>
      <button type="button" class="sr-chip" id="srMapBtn" aria-expanded="true">Hide map</button>
    </div>
  </div>
  <div id="srMapWrap"><div id="srMap" class="sr-map"><button type="button" class="sr-mapload" onclick="this.textContent='Loading map...'">Loading the map...</button></div>
  <p class="sr-legend" aria-label="Map key">{legend}<span><i class="me"></i>Your address</span></p></div>
  <p class="sr-count" id="srCount" aria-live="polite"><b>{META["n"]:,}</b> schools in B.C.</p>
  <ol class="sr-list" id="srList">{pre_cards()}</ol>
  <button type="button" class="btn sr-more" id="srMore">Show more schools</button>
  </div>
  <noscript><p>Turn on JavaScript to search and compare schools. Every city is listed below.</p></noscript>
  <div class="sr-cmp" id="srCmp" hidden><span id="srCmpN"></span><button type="button" class="btn" id="srCmpGo">Compare side by side</button><button type="button" class="sr-x" id="srCmpX" aria-label="Clear comparison">Clear</button></div>
</section>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media='all'">
<script>window.SR_LOCATORS={html.escape(json.dumps(CATCH), quote=False)};window.SR_WORDS={json.dumps(RULES.WORDS_JS)};window.SR_REG={json.dumps(reg).replace("</", "<\\/")};</script>
<script>window.SR_DATA="/data/bc-schools-fsa.json?v={META['n']}{_mt('data', 'bc-schools-fsa.json')}";</script>
<script src="/assets/school-words.js?v={_mt('assets', 'school-words.js')}" defer></script>
<script src="/assets/schools.js?v={_mt('assets', 'schools.js')}" defer></script>"""


def ld(n, site):
    top = [s for s in SCHOOLS if s["c"] == "Vancouver"][:10]
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "Top elementary schools in Vancouver by FSA results",
            "itemListElement": [{"@type": "ListItem", "position": i, "item": {"@type": "ElementarySchool", "name": s["n"],
                                 "address": {"@type": "PostalAddress", "streetAddress": s["a"], "addressLocality": s["c"], "addressRegion": "BC", "addressCountry": "CA"}}}
                                for i, s in enumerate(top, 1)]}
    ds = {"@context": "https://schema.org", "@type": "Dataset", "name": f"B.C. elementary school FSA results compared, {META['last']}",
          "description": "Average Foundation Skills Assessment results for B.C. elementary schools compared with the provincial average, from B.C. open data.",
          "url": f"{site}/news/{n['slug']}/", "license": "https://www2.gov.bc.ca/gov/content/data/policy-standards/open-data/open-government-licence-bc",
          "isBasedOn": "https://catalogue.data.gov.bc.ca/dataset/bc-schools-foundation-skills-assessment-fsa-",
          "creator": {"@type": "Organization", "name": "Nurtured by Aanchal"}, "spatialCoverage": "British Columbia, Canada"}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace("<em>", "").replace("</em>", "")}} for q, a in FAQ]}
    return "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in (item, ds, faq))


# ================= Static city and school pages (/schools/...) =================
import math, re as _re


def slug(t):
    t = t.lower().replace("’", "").replace("'", "")
    return _re.sub(r"[^a-z0-9]+", "-", t).strip("-")


BYCITY = {}
for _s in SCHOOLS:
    if not _s["ol"]:
        BYCITY.setdefault(_s["c"], []).append(_s)
ONLINE_LIST = [s for s in SCHOOLS if s["ol"]]
CITY_PAGES = sorted(BYCITY, key=lambda c: (-len(BYCITY[c]), c))      # every city with a ranked school gets a plain HTML page
TOP_CITIES = [c for c in CITY_PAGES if len(BYCITY[c]) >= 8]
CSLUG = {c: slug(c) for c in CITY_PAGES}
SY = f'{META["last"][:4]}-{META["last"][7:]}'          # 2025-26 style label for the data year
NEXT = f'{int(META["last"][:4]) + 1}-{int(META["last"][7:]) + 1}'  # 2026-27 school year
TESTS = [("L4", "Grade 4 reading"), ("N4", "Grade 4 math"), ("L7", "Grade 7 reading"), ("N7", "Grade 7 math")]
RY = META["last"][5:]  # year the results came out, e.g. 2026
TOOL = "/schools/"
METHOD = "/schools/how-ratings-work/"


def surl(s):
    return f'/schools/{s["slug"]}/'


def km(a, b):
    r = math.pi / 180
    dl, dn = (b["lat"] - a["lat"]) * r, (b["lng"] - a["lng"]) * r
    x = math.sin(dl / 2) ** 2 + math.cos(a["lat"] * r) * math.cos(b["lat"] * r) * math.sin(dn / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))


def spark_svg(tr):
    ys = META["years"]; pts = [tr.get(y) for y in ys]; vals = [v for v in pts if v is not None]
    if len(vals) < 2:
        return ""
    lo, hi = min(vals + [0]), max(vals + [0]); span = (hi - lo) or 1; W, H = 220, 60
    xy = [(i * W / (len(ys) - 1), H - 6 - (v - lo) / span * (H - 12)) for i, v in enumerate(pts) if v is not None]
    z = H - 6 - (0 - lo) / span * (H - 12)
    return (f'<svg class="sp-spark" viewBox="0 0 {W} {H}" role="img" aria-label="Five-year trend against the B.C. average">'
            f'<line x1="0" x2="{W}" y1="{z:.1f}" y2="{z:.1f}" class="sr-zero"/><polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in xy)}"/>'
            f'<circle cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="3.5"/></svg>')


def crumbs(items):
    vis = " · ".join(f'<a href="{u}">{html.escape(t)}</a>' if u else html.escape(t) for t, u in items)
    ld_ = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": t, **({"item": "https://nurturedbyaanchal.com" + u} if u else {})} for i, (t, u) in enumerate(items, 1)]}
    return f'<p class="sp-crumbs">{vis}</p>', f'<script type="application/ld+json">{json.dumps(ld_)}</script>\n'


FACTS = json.load(open(Path(__file__).parent / "school_facts.json", encoding="utf-8")) if (Path(__file__).parent / "school_facts.json").exists() else {}
ONLINE = re.compile(r"online|distributed|virtual|\bDL\b|distance|home ?learn|e-?learn", re.I)
def POBOX(s): return bool(re.match(r"\s*(p\.?\s*o\.?\s*)?box\b", s["a"] or "", re.I))
_ADM = json.load(open(Path(__file__).parent / "school_admissions.json", encoding="utf-8")) if (Path(__file__).parent / "school_admissions.json").exists() else {"admissions": {}, "catchment": {}}
ADM, CATCH = _ADM["admissions"], _ADM["catchment"]
_ADM_ORDER = ["tuition", "fees", "discounts", "how_to_apply", "priority", "deadlines", "waitlist"]
_ADM_DROP = re.compile(r"great|excellent|welcoming|vibrant|nurturing|\bstrong\b|dedicated", re.I)


def adm_html(s):
    a = ADM.get(s["slug"])
    if not a:
        return ""
    fs = sorted([f for f in a["facts"] if f["topic"] in _ADM_ORDER and not _ADM_DROP.search(f["text"])], key=lambda f: _ADM_ORDER.index(f["topic"]))[:8]
    if not fs:
        return ""
    lis = "".join(f'<li>{html.escape(x["text"])} <a class="sp-src" href="{html.escape(x["source"])}" rel="noopener" target="_blank">{html.escape(src_label(x["source"]))}</a></li>' for x in fs)
    more = f' <a href="{html.escape(a["url"])}" rel="noopener" target="_blank">Admissions page</a>' if a.get("url", "").startswith("http") else ""
    return f'<h3>Cost and how to apply</h3><ul class="sp-facts">{lis}</ul><p class="sp-sub">Fees change each year, so confirm with the school before applying.{more}</p>'


def catch_html(s):
    u = CATCH.get(str(int(s["dn"]))) if s.get("dn") and s["t"] == "P" else None
    if not u:
        return ""
    return f'<p class="sp-catch">Not sure if your home is in this school\'s catchment? <a href="{html.escape(u)}" rel="noopener" target="_blank">Check your address with {html.escape(s["d"])} school district</a>.</p>'


def band(d):
    return ("Well above average" if d >= 40 else "Above average" if d >= 10 else "About average" if d > -10 else "Below average" if d > -40 else "Well below average")


INTROS = json.load(open(Path(__file__).parent / "school_intros.json", encoding="utf-8")) if (Path(__file__).parent / "school_intros.json").exists() else {}
FACT_GROUPS = [("Grades and programs", ("grades", "programs", "french_immersion", "enrollment", "accreditation", "preschool")),
               ("The school day", ("bell_times", "school_day", "care", "before_after_care", "lunch", "uniforms", "policies")),
               ("Getting in", ("kindergarten", "catchment", "admissions", "tuition")),
               ("Clubs, sports and events", ("activities", "athletics", "community")),
               ("Building and history", ("building", "facilities", "history", "nearby")),
               ("Contact", ("contact",))]
LINK_LABELS = {"school_website": "School website", "catchment_map": "Catchment map", "kindergarten_registration": "Kindergarten registration", "french_immersion": "French immersion"}


def src_label(u):
    h = re.sub(r"^https?://(www\.)?", "", u).split("/")[0]
    return h


FACT_GROUPS2 = [("Grades and programs", ("grades", "programs", "french_immersion", "enrollment", "accreditation", "preschool", "tuition")),
                ("Before and after school", ("care", "before_after_care")),
                ("The school day", ("bell_times", "school_day", "lunch")),
                ("Getting in", ("kindergarten", "catchment", "admissions")),
                ("Clubs and sports", ("activities", "athletics"))]
_PRI = ["grades", "french_immersion", "programs", "tuition", "care", "before_after_care", "admissions", "kindergarten", "catchment", "bell_times", "athletics", "activities", "enrollment", "preschool", "school_day", "lunch", "accreditation"]
_DROP = re.compile(r"mission|committed|commitment|philosophy|cornerstone|motto|\bvision\b|values were|FCI|replacement value|projects? (enrol|enroll)|seismic|air handl|heat pump|roof|renovat|construction|capital|fundrais|PAC |PAC\.|Purdy|bake sale|movie night|pancake|newsletter|Twitter|Instagram|Facebook|blog|vice principal|head teacher|principal|supply list|uniform|hoodie|dress code|cardigan|crest|hot lunch|MunchaLunch|Munch A Lunch|lunch program|wait outside|no longer|SkyTrain|maximum potential|their potential|points of learning|San Diego|forget their lunch|ready-made meals|\b20[12]\d\b|shopping|dining|winter concert|Christmas concert|book fair|spirit day|Remembrance|Halloween|Terry Fox|(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d|20\d\d-20\d\d|\b202[5-9]\b", re.I)


def clean_facts(s):
    f = FACTS.get(s["slug"])
    if not f:
        return []
    intro = INTROS.get(s["slug"], "")
    keep, seen = [], set()
    for x in f["facts"]:
        t = x["text"].strip()
        if x["topic"] not in _PRI or _DROP.search(t) or t in intro or t.lower() in seen:
            continue
        seen.add(t.lower()); keep.append(x)
    iw = set(re.findall(r"[a-z]{4,}", intro.lower()))
    def dup(t):
        w = set(re.findall(r"[a-z]{4,}", t.lower()))
        return bool(w) and len(w & iw) / len(w) >= 0.6
    keep = [dict(x, topic=("programs" if re.search(r"strong ?start|preschool", x["text"], re.I) else x["topic"])) for x in keep if not dup(x["text"])]
    keep.sort(key=lambda x: _PRI.index(x["topic"]))
    return keep[:8]


def facts_html(s):
    f = FACTS.get(s["slug"])
    items_all = clean_facts(s)
    adm = adm_html(s)
    if not items_all and not adm:
        return ""
    f = f or {"facts": [], "links": {}, "on": ""}
    parts = [adm] if adm else []
    for title, topics in FACT_GROUPS2:
        items = [x for x in items_all if x["topic"] in topics]
        if not items: continue
        lis = "".join(f'<li>{html.escape(x["text"])} <a class="sp-src" href="{html.escape(x["source"])}" rel="noopener" target="_blank">{html.escape(src_label(x["source"]))}</a></li>' for x in items)
        parts.append(f"<h3>{title}</h3><ul class=\"sp-facts\">{lis}</ul>")
    links = " · ".join(f'<a href="{html.escape(u)}" rel="noopener" target="_blank">{LINK_LABELS.get(k, k.replace("_", " ").capitalize())}</a>' for k, u in f["links"].items())
    bby = (' Kindergarten registration and French immersion for all Burnaby public schools are on the <a href="/schools/burnaby/#burnaby-registration">Burnaby schools page</a>.'
           if s["c"] == "Burnaby" and s["t"] == "P" else "")
    from datetime import date as _d
    try:
        when = _d.fromisoformat(f["on"]).strftime("%B %-d, %Y")
    except Exception:
        when = ""
    return (f'<h2 id="parents">What parents should know about {html.escape(s["n"])}</h2>'
            f'<p class="sp-sub">From the school&#x27;s and district&#x27;s own websites{", checked " + when if when else ""}. Each line links to its source.{bby}</p>'
            + "".join(parts) + (f'<p class="sp-links">{links}</p>' if links else ""))


_YR = {}


def year_rating(y, v):
    if y not in _YR:
        vals = sorted((x["tr"][y] for x in SCHOOLS if y in x["tr"]), reverse=True)
        _YR[y] = vals
    vals = _YR[y]; n = len(vals)
    r = 1 + sum(1 for t in vals if t > v)
    return round(10 * (n - r) / (n - 1), 1) if n > 1 else 10.0, r, n


def trend_html(s):
    data = yearly(s)
    if not data:
        return ""
    band = lambda v: "b4" if v >= 8 else "b3" if v >= 6 else "b2" if v >= 4 else "b1"
    cols = "".join(
        f'<li class="rc-col{" rc-now" if i == len(data) - 1 else ""}"><span class="rc-val">{v:.1f}</span>'
        f'<span class="rc-bar {band(v)}" style="height:{max(v, 0.3) * 8.5:.0f}%" title="{y}: {v:.1f} out of 10, #{r:,} in B.C."></span>'
        f'<span class="rc-yr">{y}</span><span class="rc-rk">#{r:,}</span></li>'
        for i, (y, v, r) in enumerate(data))
    chart = (f'<figure class="rchart"><ol class="rc-cols" aria-label="Rating out of 10 by school year">{cols}'
             f'<li class="rc-mid" aria-hidden="true"><span>5.0 = B.C. middle</span></li></ol>'
             f'<figcaption>Bars show the rating out of 10 for each year; the number under the year is that year\'s rank in B.C.</figcaption></figure>')
    return (f'<h3 id="trend">How the rating changed each year</h3><p>{trend_sentence(s, data)}</p>{chart}'
            f'<p class="tr-avg"><strong>Overall: {rt(s)} out of 10, #{s["r"]:,} in B.C.</strong> This combines the last three years, so one unusual year doesn\'t swing it.</p>'
            f'<p class="sp-sub">Each year uses that year\'s {grades_tested(s)} reading and math tests, written in the fall.</p>')


_ROOT = Path(__file__).parent.parent
SNEWS = json.load(open(_ROOT / "data" / "school_news.json", encoding="utf-8")) if (_ROOT / "data" / "school_news.json").exists() else {}
STIPS = json.load(open(Path(__file__).parent / "school_tips.json", encoding="utf-8")) if (Path(__file__).parent / "school_tips.json").exists() else {}


def _d(iso):
    from datetime import date as _dd
    try:
        return _dd.fromisoformat(iso).strftime("%b %-d, %Y")
    except Exception:
        return ""


def news_html(s):
    n = SNEWS.get(s["slug"]) or {}
    items = n.get("items") or []
    if not items:
        return ""
    lis = "".join(f'<li><a href="{html.escape(i["link"])}" rel="noopener nofollow" target="_blank">{html.escape(i["title"])}</a>'
                  f'<span class="sr-sub">{html.escape(i.get("source") or "")}{" · " if i.get("source") else ""}{_d(i["date"])}</span></li>' for i in items)
    return (f'<h2 id="news">Latest news about {html.escape(s["n"])}</h2><ul class="sp-news">{lis}</ul>'
            f'<p class="sp-sub">Headlines link to the school, the district or the news outlet. Checked {_d(n.get("checked", ""))}.</p>')


def tips_html(s):
    tips = STIPS.get(s["slug"]) or []
    shown = "".join(f'<blockquote class="sp-tip"><p>{html.escape(t["text"])}</p><cite>{html.escape(t.get("who") or "A parent")}, {html.escape(t.get("when", ""))}</cite></blockquote>' for t in tips)
    subj = f"Parent tip: {s['n']} ({s['slug']})"
    form = (f'<form class="sp-tipform" onsubmit="var f=this,b=encodeURIComponent(f.tip.value+\'\\n\\nName to show: \'+(f.who.value||\'A parent\'));location.href=\'mailto:aanchal@nurturedbyaanchal.com?subject={html.escape(subj).replace(" ", "%20")}&body=\'+b;return false">'
            '<label for="tip">Your tip</label><textarea id="tip" name="tip" rows="4" required maxlength="1200" placeholder="Drop-off, before-school care, the parent community, what you wish you knew..."></textarea>'
            '<label for="who">First name to show (optional)</label><input id="who" name="who" maxlength="40" placeholder="A parent">'
            '<p class="sp-sub">Please don\'t name teachers, staff or children. Tips are read before they appear here.</p>'
            '<button class="btn" type="submit">Send my tip</button></form>')
    if shown:
        return f'<h2 id="tips">What parents say</h2>{shown}<details class="sp-tipbox"><summary>Share a tip</summary>{form}</details>'
    return (f'<details class="sp-tipbox" id="tips"><summary>Know {html.escape(s["n"])}? Share a tip for families thinking about it.</summary>{form}</details>')

NOTES = json.load(open(Path(__file__).parent / "school_notes.json", encoding="utf-8")) if (Path(__file__).parent / "school_notes.json").exists() else {}
EN_YEAR = _yl(ENROL["meta"].get("year", "2025/2026")) if ENROL["meta"] else ""
EN_CREDIT = (f'School size and grades: B.C. Data Catalogue, <a href="{ENROL["meta"]["url"]}" rel="noopener" target="_blank">{ENROL["meta"]["source"]}</a>, {EN_YEAR}. '
             if ENROL["meta"] else "")
_PROGS = [(r"international baccalaureate|\bIB\b", "International Baccalaureate (IB)"), (r"montessori", "Montessori"), (r"late french immersion", "Late French immersion"),
          (r"mandarin", "Mandarin"), (r"spanish", "Spanish"), (r"punjabi", "Punjabi"), (r"reggio", "Reggio-inspired"), (r"\btraditional (school|program)", "Traditional program"),
          (r"fine arts|arts[- ]focused", "Fine arts"), (r"\bband\b|\bstrings?\b|orchestra", "Band or strings"), (r"\bmusic (program|class|education)", "Music"), (r"(hockey|soccer|basketball|baseball|lacrosse|sports?) academy", "Sports academy"), (r"outdoor (learning|education|school)|nature[- ]based|forest school", "Outdoor learning"),
          (r"\bste(a)?m\b|robotics|coding", "STEM or STEAM"), (r"challenge program|gifted", "Challenge or gifted program")]
_CARE = re.compile(r"before[- ](and[- ]after[- ])?school care|after[- ]school (care|program|club)|before (and|&) after|out[- ]of[- ]school care|school[- ]age care|before[- ]care|after[- ]care", re.I)
_NOCARE = re.compile(r"^the school (does not|doesn't) (provide|offer|have) (any )?(before|after)", re.I)
_NEG = re.compile(r"does not|doesn't|\bno\b|not (offer|provide|available)", re.I)


def programs(s):
    out = []
    if s["fi"]: out.append("French immersion")
    if s["fr"]: out.append("Francophone program")
    texts = " ".join(f["text"] for f in (FACTS.get(s["slug"]) or {}).get("facts", []) if f.get("topic") in ("programs", "french_immersion", "kindergarten", "activities", "athletics") and not _NEG.search(f["text"]))
    texts += " " + INTROS.get(s["slug"], "")
    for rx, lab in _PROGS:
        if re.search(rx, texts, re.I) and lab not in out and not (lab == "Late French immersion" and not s["fi"]):
            out.append(lab)
    return out[:6]


def care(s):
    ts = [f["text"] for f in (FACTS.get(s["slug"]) or {}).get("facts", []) if f.get("topic") in ("care", "before_after_care")]
    if any(_NOCARE.search(x) for x in ts): return "No"
    if any(_CARE.search(x) and not _NEG.search(x) for x in ts): return "Yes"
    return None


# ---- contact details from the school's and district's own pages (school_facts.json) ----
from urllib.parse import urlparse as _up
_NOT_SCHOOL = re.compile(r"(gov\.bc\.ca|gc\.ca|canada\.ca|facebook|instagram|twitter|x\.com|youtube|linkedin|wikipedia|cbc\.ca|ctvnews|globalnews|vancouversun|theprovince|vancouverisawesome|dailyhive|bclocalnews|castanet|timescolonist|nsnews|richmond-news|tri-citynews|burnabynow|surreynowleader|google\.|maps\.|issuu|yumpu|scribd|smore|padlet|sites\.google|wixsite|blogspot|wordpress\.com)", re.I)
_HOSTS = {}
for _slug, _v in FACTS.items():
    for _f in _v.get("facts", []):
        _h = _up(_f.get("source") or "").netloc.lower().removeprefix("www.")
        if _h:
            _HOSTS.setdefault(_h, set()).add(_slug)
_SHARED = {h for h, ss in _HOSTS.items() if len(ss) >= 3}
_SEGS = {}
for _slug, _v in FACTS.items():
    for _f in _v.get("facts", []):
        _pu = _up(_f.get("source") or "")
        _seg = _pu.path.strip("/").split("/")[0].lower()
        if _seg:
            _SEGS.setdefault((_pu.netloc.lower().removeprefix("www."), _seg), set()).add(_slug)
_PHONE = re.compile(r"\(?\b(\d{3})\)?[ .-](\d{3})[ .-](\d{4})\b")


def website(s):
    """The school's own website: a link the facts list names, else the one host only this school's facts come from."""
    f = FACTS.get(s["slug"]) or {}
    u = (f.get("links") or {}).get("school_website")
    if u:
        return u
    count = {}
    for x in f.get("facts", []):
        src = x.get("source") or ""
        h = _up(src).netloc.lower().removeprefix("www.")
        if not h or h in _SHARED or _NOT_SCHOOL.search(h) or src.lower().endswith(".pdf"):
            continue
        count[h] = count.get(h, 0) + 1
    words = [w for w in re.findall(r"[a-z]{4,}", s["n"].lower()) if w not in ("school", "elementary", "academy", "community", "secondary", "christian", "catholic")]
    if not count:
        # district sites that give each school a folder, e.g. vsb.bc.ca/queen-elizabeth/
        for x in f.get("facts", []):
            pu = _up(x.get("source") or "")
            seg = pu.path.strip("/").split("/")[0].lower()
            h = pu.netloc.lower().removeprefix("www.")
            if h in _SHARED and seg and not seg.endswith(".pdf") and not h.startswith("facilitiesreview") and not re.search(r"project|replacement|review|consult", seg) and any(w[:5] in seg.replace("-", "") for w in words) and _SEGS.get((h, seg)) == {s["slug"]}:
                return f"https://{pu.netloc}/{seg}"
        return None
    h = max(count, key=lambda k: (count[k], k))
    if count[h] < 2 and not any(w[:5] in h.replace("-", "") for w in words):
        return None
    return f"https://{h}/"


def phone(s):
    for x in (FACTS.get(s["slug"]) or {}).get("facts", []):
        if x.get("topic") == "contact" and re.search(r"phone|call|tel", x["text"], re.I):
            m = _PHONE.search(x["text"])
            if m:
                return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    return None


def district_name(s):
    """'Vancouver school district' instead of a code like SD39."""
    if s["t"] != "P" or not s.get("d"):
        return ""
    return f'{s["d"]} school district'


def grades_tested(s):
    return "Grade 4 and 7" if ("L7" in s["cl"] or "N7" in s["cl"]) else "Grade 4"


# ---- progress over the five years we hold ----
def yearly(s):
    """[(label, rating out of 10, B.C. rank)] for every year this school has results."""
    out = []
    for y in META["years"]:
        if y in s["tr"]:
            sc, r, n = year_rating(y, s["tr"][y])
            out.append((f"{y}-{str(int(y) + 1)[2:]}", sc, r))
    return out


def progress(s):
    """'climbing', 'steady' or 'slipping' from the straight-line trend of the yearly ratings (needs 3 years or more)."""
    d = yearly(s)
    if len(d) < 3:
        return None
    xs = [int(l[:4]) for l, _, _ in d]; ys = [v for _, v, _ in d]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return "climbing" if slope >= 0.3 else "slipping" if slope <= -0.3 else "steady"


PROGRESS_TEXT = {"climbing": "Climbing", "steady": "Steady", "slipping": "Slipping"}


def progress_html(s):
    p = progress(s)
    if not p:
        return ""
    return (f'<p class="sc-prog sc-prog-{p}"><span class="sc-prog-lab">{PROGRESS_TEXT[p]}</span> '
            f'over the last {len(yearly(s))} years. <a href="#trend">See each year</a></p>')


def trend_sentence(s, d):
    nm = html.escape(s["n"])
    if len(d) == 1:
        return f"{nm} rated {d[0][1]:.1f} out of 10 in {d[0][0]} (#{d[0][2]:,} in B.C.)."
    vals = [v for _, v, _ in d]
    lo, hi = min(vals), max(vals)
    each = ", ".join(f"{v:.1f} in {l}" for l, v, _ in d)
    p = progress(s)
    if p == "climbing":
        verdict = "Overall, the school has been climbing."
    elif p == "slipping":
        verdict = "Overall, results have been slipping."
    elif p == "steady":
        verdict = "Overall, results have held steady." if hi - lo < 1.5 else "Results go up and down from year to year, with no clear direction overall."
    else:
        verdict = ""
    return f"Over {len(d)} years, {nm}'s yearly rating has ranged from {lo:.1f} to {hi:.1f} out of 10: {each}. {verdict}".strip()


# ---- schools like this one: same type, similar size, shared programs, close enough to visit ----
_PROG_CACHE = {}


def progs_cached(s):
    if s["id"] not in _PROG_CACHE:
        _PROG_CACHE[s["id"]] = set(programs(s))
    return _PROG_CACHE[s["id"]]


def like_this(s, exclude, n=4):
    if s["lat"] is None or s["ol"]:
        return []
    my_en = (EN.get(s["id"]) or {}).get("en"); my_p = progs_cached(s)
    out = []
    for x in SCHOOLS:
        if x is s or x["id"] in exclude or x["lat"] is None or x["ol"] or x["t"] != s["t"] or x["k12"] != s["k12"]:
            continue
        d = km(s, x)
        if d > 40:
            continue
        en = (EN.get(x["id"]) or {}).get("en")
        if my_en and en and not (0.65 <= en / my_en <= 1.5):
            continue
        if bool(x["fi"]) != bool(s["fi"]):
            continue
        shared = len(my_p & progs_cached(x))
        if my_p and not shared:
            continue
        out.append((-shared, d, x))
    out.sort(key=lambda t: (t[0], t[1]))
    return [x for _, _, x in out[:n]]


_SS = re.compile(r"strong ?start", re.I)
_PRE = re.compile(r"\bpre-?school\b|\bpre-?k\b|pre-?kindergarten", re.I)
_JK = re.compile(r"junior kindergarten", re.I)
_GONE = re.compile(r"relocat|moved|no longer|nearby|neighbouring|neighboring|closed", re.I)


def early(s):
    """Early-years programs the school's or district's own pages list for this school."""
    ts = [f["text"] for f in (FACTS.get(s["slug"]) or {}).get("facts", []) if not _NEG.search(f["text"]) and not _GONE.search(f["text"])]
    out = []
    if any(_JK.search(x) for x in ts): out.append("Junior kindergarten")
    if any(_SS.search(x) for x in ts): out.append("StrongStart")
    if any(_PRE.search(x) for x in ts): out.append("Preschool")
    return out


def tested(s):
    return round(s["ex"] * s["p"] / 100) if s["p"] is not None else None


def extra_row(s):
    e = EN.get(s["id"]) or {}
    return [e.get("gr"), e.get("en"), programs(s), care(s)]


def remind_html(place, slug_=""):
    subj = f"Kindergarten reminders for {place}".replace(" ", "%20")
    body = f"Hi Aanchal, please email me kindergarten registration reminders for {place}.".replace(" ", "%20")
    return (f'<div class="sp-remind"><p class="sp-remind-h">Get kindergarten registration reminders for {html.escape(place)}</p>'
            f'<p>Registration dates are easy to miss. Email us and we\'ll remind you before registration opens.</p>'
            f'<a class="btn" href="mailto:aanchal@nurturedbyaanchal.com?subject={subj}&amp;body={body}">Email me reminders</a></div>')


def card_html(s):
    e = EN.get(s["id"]) or {}
    pr = programs(s); cr_ = care(s); tz = tested(s); web = website(s); ph = phone(s)
    u = CATCH.get(str(int(s["dn"]))) if s.get("dn") and s["t"] == "P" else None
    rank = f'#{s["r"]:,} of {META["n"]:,} in B.C.' + (f' · #{s["cr"]} of {s["cn"]} in {html.escape(s["c"])}' if (s.get("cn") or 0) > 1 and s.get("cr") else "")
    cells = [("Type", "Independent school" if s["t"] == "I" else "Public school")]
    if district_name(s):
        cells.append(("School district", html.escape(district_name(s))))
    cells += [("Grades", html.escape(e["gr"]) if e.get("gr") else "Ask the school"),
              ("School size", f'{e["en"]:,} students' if e.get("en") else "Not published"),
              ("Students tested", (f"{tz} in fall {META['last'][:4]}" if tz is not None else f"About {s['ex']} in fall {META['last'][:4]}")),
              ("Programs", html.escape(", ".join(pr)) if pr else "Ask the school"),
              ("Before and after school care", cr_ or "Ask the school")]
    ey = early(s)
    if ey:
        cells.append(("Under 5s", ", ".join(ey)))
    if web:
        cells.append(("Website", f'<a href="{html.escape(web)}" rel="noopener" target="_blank">{html.escape(re.sub(r"^https?://(www[.])?", "", web).rstrip("/"))}</a>'))
    if ph:
        cells.append(("Phone", f'<a href="tel:+1{ph.replace("-", "")}">{ph}</a>'))
    grid = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in cells)
    wrote = tz if tz is not None else s["ex"]
    small = (f'<p class="sc-small"><strong>Small sample:</strong> only {s["ex"]} students were expected to write the tests, '
             f'so one class can move this rating a lot from year to year.</p>' if s["ex"] < RULES.SMALL else
             f'<p class="sc-small"><strong>Small sample:</strong> only {wrote} students wrote the tests in fall {META["last"][:4]}, '
             f'so a few children can move this rating a lot from year to year.</p>' if wrote < RULES.SMALL else "")
    return (f'<div class="sc" id="summary"><div class="sc-top"><p class="sc-rate"><b>{rt(s)}</b><span>out of 10</span></p>'
            f'<p class="sc-rank">{rank}</p></div>'
            f'<p class="sc-plain">Rated {rt(s)} out of 10 on B.C.\'s {grades_tested(s)} reading and math tests, compared with every elementary school in B.C.</p>'
            f'<p class="sc-what">These are the Foundation Skills Assessment (FSA) tests that every B.C. student writes in Grade 4 and Grade 7. '
            f'The rating uses the last three years of results. <a href="{METHOD}">How ratings work</a></p>'
            f'{progress_html(s)}{small}<dl class="sc-grid">{grid}</dl>'
            f'<p class="sc-act"><a class="btn" href="/schools/compare/?add={s["id"]}">Compare</a>'
            + (f' <a class="sc-link" href="{html.escape(u)}" rel="noopener" target="_blank">Check the catchment ({html.escape(s["d"])})</a>' if u else "")
            + '</p></div>')


def note_html(s):
    n = NOTES.get(s["slug"])
    if not n or not (n.get("text") or "").strip():
        return ""
    return (f'<aside class="sp-note"><h2>Aanchal\'s note</h2><p>{html.escape(n["text"]).replace(chr(10), "<br>")}</p>'
            + (f'<p class="sp-sub">{html.escape(n["date"])}</p>' if n.get("date") else "") + "</aside>")


_INNEWS = None


def in_news(s):
    """Our own news stories about this school (school name and city both in the story's title or summary)."""
    global _INNEWS
    if _INNEWS is None:
        try:
            from news import NEWS
        except Exception:
            NEWS = []
        _INNEWS = [n for n in NEWS if n.get("slug") and n.get("title")]
    nm = s["n"].lower().replace(" school", "").strip()
    if len(nm) < 8:
        return ""
    hits = [n for n in _INNEWS if nm in (n["title"] + " " + n.get("summary", "")).lower() and s["c"].lower() in (n["title"] + " " + n.get("summary", "")).lower()]
    if not hits:
        return ""
    n = sorted(hits, key=lambda x: x.get("date", ""), reverse=True)[0]
    return (f'<p class="sp-innews"><strong>In the news:</strong> <a href="/news/{n["slug"]}/">{html.escape(n["title"])}</a>'
            f' <span class="sr-sub">{html.escape(n.get("date_label", ""))}</span></p>')


def school_page(s):
    p = META["prov"]
    kind = "independent" if s["t"] == "I" else "public"
    dist = f'SD{int(s["dn"])} {s["d"]}' if s["dn"] and s["t"] == "P" else ""
    rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{s["cl"][k] if k in s["cl"] else "Not reported"}</td><td>{p[k]}</td>'
        f'<td>{(f"<strong>{band(s['cl'][k] - p[k])}</strong><br><span class=\"sr-sub\">" + ((str(abs(round(s['cl'][k] - p[k]))) + (" points higher" if s['cl'][k] > p[k] else " points lower")) if round(s['cl'][k] - p[k]) else "Same score") + "</span>") if k in s["cl"] else ""}</td></tr>' for k, lab in TESTS)
    yrs = "".join(f'<tr><th scope="row">{y}-{str(int(y) + 1)[2:]}</th><td>{sgn(s["tr"][y])}</td></tr>' for y in META["years"] if y in s["tr"])
    near = []
    if s["lat"] is not None:
        near = sorted((x for x in SCHOOLS if x is not s and x["lat"] is not None and not x["ol"]), key=lambda x: km(s, x))[:6]
    nrows = "".join(f'<tr><td><a href="{surl(x)}">{html.escape(x["n"])}</a><span class="sr-sub">{pub_label(x)} · {km(s, x):.1f} km</span></td>'
                    f'<td class="sr-num">{rt(x)}/10</td><td class="sr-num">#{x["r"]} of {META["n"]:,}</td></tr>' for x in near)
    part = (f'{s["p"]}% of the {s["ex"]} students expected to write the FSA in {SY} wrote it.' if s["p"] is not None
            else f'{s["ex"]} students were expected to write the FSA in {SY}. The province hides exact participation counts for small groups.')
    if s["p"] is not None and s["p"] < 70:
        part += " With fewer students writing, the average says less about the whole school."
    small = f' Only {s["ex"]} students were expected to write, so one class can move its results a lot from year to year.' if s["ex"] < 20 else ""
    good = (f'By test results, it rates {rt(s)} out of 10 and ranks #{s["r"]:,} of {META["n"]:,} elementary schools in B.C.'
            + (f', and #{s["cr"]} of {s["cn"]} in {s["c"]}' if (s.get("cn") or 0) > 1 else '') + ', using the last three years of results.')
    good += " Test scores are one piece. Visit, ask how the school supports kids like yours, and talk to families there."
    faq = [(f'Is {s["n"]} a good school?', good),
           (f'Where is {s["n"]}?', (f'In {html.escape(s["c"])}, BC. Its listed address is a post office box ({html.escape(s["a"])}), so check the school website for directions.' if POBOX(s) else f'{html.escape(s["a"])}, {html.escape(s["c"])}, BC {s["pc"][:3]} {s["pc"][3:]}.')),
           *([(f'How much does {s["n"]} cost?', html.escape(next(f["text"] for f in ADM[s["slug"]]["facts"] if f["topic"] == "tuition") + " Fees change each year, so confirm with the school."))] if s["slug"] in ADM and any(f["topic"] == "tuition" for f in ADM[s["slug"]]["facts"]) else []),
           *([(f'How do I know if my home is in the {s["n"]} catchment?', f'Check your address with the {html.escape(s["d"])} school district\'s official lookup: {CATCH[str(int(s["dn"]))]}')] if catch_html(s) else []),
           (f'Does {s["n"]} offer French immersion?', "Yes, according to the province's school list." if s["fi"] else "Not according to the province's school list.")]
    cr_html, cr_ld = crumbs([("School rankings", "/schools/")] + ([("Online schools", "/schools/online/")] if s["ol"] else [(s["c"], f'/schools/{CSLUG[s["c"]]}/')] if s["c"] in CSLUG else []) + [(s["n"], "")])
    maps = f'https://www.google.com/maps/search/?api=1&query={html.escape(s["n"] + ", " + ("" if POBOX(s) else s["a"] + ", ") + s["c"] + " BC").replace(" ", "+")}'
    tags = []
    if s["fi"]: tags.append('<span class="sr-tag">French immersion</span>')
    if s["ol"]: tags.append('<span class="sr-tag">Online school</span>')
    if s["k12"]: tags.append('<span class="sr-tag">Includes secondary grades</span>')
    if s["fr"]: tags.append('<span class="sr-tag">Francophone program</span>')
    if s["full"]: tags.append('<span class="sr-tag warn">VSB: full for 2026-27 kindergarten</span>')
    near_ids = {x["id"] for x in near}
    like = like_this(s, near_ids)
    lrows = "".join(f'<tr><td><a href="{surl(x)}">{html.escape(x["n"])}</a><span class="sr-sub">{pub_label(x)} · {km(s, x):.1f} km'
                    + (f' · {", ".join(sorted(progs_cached(x) & progs_cached(s)))}' if progs_cached(x) & progs_cached(s) else "")
                    + f'</span></td><td class="sr-num">{rt(x)}/10</td><td class="sr-num">#{x["r"]} of {META["n"]:,}</td></tr>' for x in like)
    dname = district_name(s)
    about = (f'{html.escape(s["n"])} is {"an" if kind == "independent" else "a"} {kind} elementary school '
             f'{"in" if POBOX(s) else "at " + html.escape(s["a"]) + " in"} {html.escape(s["c"])}'
             + (f", in the {html.escape(dname)}" if dname else "") + ".")
    kg = (reg_html(s['dn'], 2) + remind_html(s["c"])) if s["t"] == "P" else ""
    notes = " ".join(x for x in ("Online schools are ranked in B.C. only, not within a city. <a href='/schools/online/'>All online schools</a>." if s["ol"] else "",
                                 "This school also teaches secondary grades, so it is kept out of the elementary top lists." if s["k12"] else "",
                                 "Because fewer than 20 students wrote the tests, it is kept out of top lists and city ranks." if s["ex"] < RULES.SMALL else "") if x)
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>{html.escape(s["n"])} ranking {NEXT}</h1>
<p class="sp-sub">{"Independent" if s["t"] == "I" else "Public"} {"online school based" if s["ol"] else "elementary school"} in {html.escape(s["c"])}. {" ".join(tags)}</p>
{in_news(s)}{card_html(s)}
{f'<p class="sp-sub">{notes}</p>' if notes else ''}
<h2 id="about">About {html.escape(s["n"])}</h2>
{f'<p class="sp-intro">{html.escape(INTROS[s["slug"]])}</p>' if s["slug"] in INTROS else ''}
<p>{about}{small}</p>
{'<p class="sr-warn">The Vancouver School Board listed this school as full for 2026-27 kindergarten. It names full schools for 2027-28 on January 31, 2027. Priority registration runs November 1, 2026 to January 31, 2027.</p>' if s["full"] else ''}
{note_html(s)}
{facts_html(s)}
{news_html(s)}
<h2 id="results">How students here did on B.C.'s reading and math tests</h2>
<p>Every fall, all Grade 4 and Grade 7 students in B.C. write the same provincial reading and math tests, the Foundation Skills Assessment (FSA). The scores are points, not percentages. A typical B.C. student scores around 470, so the question is how far above or below that this school's students land.</p>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">Test (fall {META["last"][:4]})</th><th scope="col">Students here averaged</th><th scope="col">All of B.C. averaged</th><th scope="col">How this school compares</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sp-sub">Within 10 points of B.C. is about average; 40 or more points is a big difference.</p>
{trend_html(s)}
<h3>How many students wrote the test</h3>
<p>{part}</p>
{f'<h2>Nearby elementary schools</h2><div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School</th><th scope="col">Rating</th><th scope="col">Rank in B.C.</th></tr></thead><tbody>{nrows}</tbody></table></div>' if nrows else ''}
{f'<h2 id="like">Schools like this one</h2><p class="sp-sub">{"Independent" if s["t"] == "I" else "Public"} schools within 40 km of a similar size{", with French immersion" if s["fi"] else ""}{" and the same programs" if progs_cached(s) else ""}.</p><div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School</th><th scope="col">Rating</th><th scope="col">Rank in B.C.</th></tr></thead><tbody>{lrows}</tbody></table></div>' if lrows else ''}
<p class="sp-links"><a class="btn" href="/schools/compare/?add={s["id"]}">Compare with other schools</a> <a href="{maps}" target="_blank" rel="noopener">Map and directions</a>{f' · <a href="/schools/{CSLUG[s["c"]]}/">All schools in {html.escape(s["c"])}</a>' if s["c"] in CSLUG else ''}</p>
{kg}
{tips_html(s)}
<h2>Questions parents ask</h2>
<div class="sr-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in faq)}</div>
<p><small>How we calculate this: the gap between the school's average FSA score and the B.C. average in each of the four tests, averaged over three school years. {BASIS}. Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. {EN_CREDIT}Not affiliated with the Fraser Institute. <a href="{METHOD}">How ratings work</a>.</small></p>
</div></section>
"""
    ld_ = {"@context": "https://schema.org", "@type": "ElementarySchool", "name": s["n"],
           "address": {"@type": "PostalAddress", **({} if POBOX(s) else {"streetAddress": s["a"]}), "addressLocality": s["c"], "addressRegion": "BC", "postalCode": s["pc"], "addressCountry": "CA"}}
    _site = ((FACTS.get(s["slug"]) or {}).get("links") or {}).get("school_website")
    if _site:
        ld_["url"] = _site
        ld_["sameAs"] = [_site]
    if s["lat"] is not None:
        ld_["geo"] = {"@type": "GeoCoordinates", "latitude": s["lat"], "longitude": s["lng"]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    extra = cr_ld + f'<script type="application/ld+json">{json.dumps(ld_)}</script>\n<script type="application/ld+json">{json.dumps(fq)}</script>\n'
    title = f'{s["n"]} ranking {NEXT}: FSA results'
    if len(title) > 60:
        title = f'{s["n"]} ranking {NEXT}'
    if _NAME_COUNT.get(s["n"].lower(), 0) > 1:   # Dec 20, 2026: the same name in more than one place gets the city, so titles differ
        title = f'{s["n"]}, {s["c"]}: {NEXT} ranking'
    _nw = re.search(r'">([^<]+)</a>', in_news(s))
    desc = md(((html.unescape(_nw.group(1)) + ". Also: ") if _nw else "") + (f'{s["n"]} ({s["c"]}) ranking {NEXT}: rated {rt(s)}/10, #{s["r"]:,} of {META["n"]:,} B.C. elementary schools by FSA results. '
            + ('Tuition and how to apply, ' if s["slug"] in ADM else ('Catchment check, ' if catch_html(s) else '')) + 'trend, nearby schools.'))
    return title, desc, extra, body


_NAME_COUNT = {}
for _s in SCHOOLS:
    _NAME_COUNT[_s['n'].lower()] = _NAME_COUNT.get(_s['n'].lower(), 0) + 1


def _a(u, t): return f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'
# Kindergarten 2027-28 key dates by school district number, from each district's own site (checked Dec 12 and Dec 17, 2026)
REG = {
    41: ("Burnaby", ['Registration for 2027-28, including kindergarten, opens in February 2027; the district hasn\'t posted the exact day yet. Every registration received in February gets equal priority, so there is no need to apply on day one (' + _a("https://burnabyschools.ca/registration/", "burnabyschools.ca") + ').',
                     'French immersion applications are accepted in February, with a lottery in early March (' + _a("https://burnabyschools.ca/french-immersion/", "burnabyschools.ca") + ').']),
    38: ("Richmond", ['Kindergarten registration for 2027-28 opened November 1, 2026, online, for children born in 2022 (' + _a("https://sd38.bc.ca/student-registration/kindergarten-registration/", "sd38.bc.ca") + ').',
                      'Register during the priority 1 period, November 1 to January 15, for the best chance at your catchment school. Placement emails go out by February 12, 2027 (' + _a("https://sd38.bc.ca/student-registration/kindergarten-registration/", "sd38.bc.ca") + ').']),
    39: ("Vancouver", ['Priority kindergarten registration runs from November 1 to January 31. You register at your catchment school first, then you can apply for district choice programs such as French immersion (' + _a("https://www.vsb.bc.ca/page/5195", "vsb.bc.ca") + ').',
                       'Full schools for 2027-28 are decided on January 31, 2027. In 2026-27, 14 of the Vancouver School Board’s 87 public elementary schools were full (' + _a("https://www.vsb.bc.ca/page/5195", "vsb.bc.ca") + ').']),
    43: ("Coquitlam", ['Programs of choice (French immersion, Mandarin bilingual, Montessori) take online applications from January 7 at 9 a.m. to January 13 at 4 p.m., 2027 (' + _a("https://sd43.bc.ca/registration-information", "sd43.bc.ca") + ').',
                       'Kindergarten registration for September 2027 is February 2 to 5, 2027, by emailing your documents to your catchment school. It covers Coquitlam, Port Coquitlam, Port Moody, Anmore and Belcarra (' + _a("https://sd43.bc.ca/kindergarten-registration", "sd43.bc.ca") + ').']),
    36: ("Surrey", ['Children born in 2022 can start kindergarten in September 2027. Registration for the next school year begins in January, at your catchment school (' + _a("https://surreyschools.ca/school-registration", "surreyschools.ca") + ').',
                    'Early French immersion and other programs of choice are filled by a district lottery each February (' + _a("https://www.surreyschools.ca/page/1051/school-registration", "surreyschools.ca") + ').']),
    45: ("West Vancouver", ['The early French immersion kindergarten lottery period for 2027-28 opened October 15, 2026, with placements in early December (' + _a("https://westvancouverschools.ca/admissions/admissions-timelines/", "westvancouverschools.ca") + ').',
                            'Admissions applications for all grades open January 15, 2027 at 8 a.m. (' + _a("https://westvancouverschools.ca/admissions/admissions-timelines/", "westvancouverschools.ca") + ').']),
    73: ("Kamloops-Thompson", ['Kindergarten registration week for catchment schools is February 1 to 5, 2027 (' + _a("https://www.sd73.bc.ca/register-for-school", "sd73.bc.ca") + ').',
                               'Schools of Choice registration week, including French immersion, is January 18 to 22, 2027, until noon on the 22nd. It is not first come, first served: if there are more children than seats, there is a random draw (' + _a("https://www.sd73.bc.ca/register-for-school", "sd73.bc.ca") + ').']),
    23: ("Central Okanagan", ['Registration for 2027-28 opens February 1, 2027 at 7 a.m., with an online enrolment application for your catchment school (' + _a("https://sd23.bc.ca/school-enrollment", "sd23.bc.ca") + ').',
                              'A French immersion kindergarten information session is on January 12, 2027, online (' + _a("https://sd23.bc.ca/school-enrollment", "sd23.bc.ca") + ').']),
    68: ("Nanaimo Ladysmith", ['2027-28 registration is listed as coming soon. Early French immersion registration (kindergarten and Grade 1) runs January 6 at 8 a.m. to January 31, 2027 (' + _a("https://www.sd68.bc.ca/registration-information/", "sd68.bc.ca") + ').']),
    57: ("Prince George", ['Online kindergarten registration for September 2027 opens in January 2027; the district will post the exact date. Children who turn 5 on or before December 31, 2027 can start (' + _a("https://sd57.bc.ca/families-communities/registrations/", "sd57.bc.ca") + ').']),
    61: ("Greater Victoria", ['Early French immersion registration (kindergarten and Grade 1) is January 11 to 15, 2027 (' + _a("https://www.sd61.bc.ca/registration/", "sd61.bc.ca") + ').',
                             'English kindergarten registration is January 25 to 29, 2027 (' + _a("https://www.sd61.bc.ca/registration/", "sd61.bc.ca") + ').']),
    62: ("Sooke", ['Nature kindergarten and French immersion kindergarten registration is January 11 to 15, 2027. Nature kindergarten needs a mandatory in-person session first (' + _a("https://www.sd62.bc.ca/node/71", "sd62.bc.ca") + ').',
                   'Regular kindergarten registration is January 25 to 29, 2027, at your in-catchment school, and stays open after that (' + _a("https://www.sd62.bc.ca/node/71", "sd62.bc.ca") + ').']),
    42: ("Maple Ridge-Pitt Meadows", ['Kindergarten registration for 2027-28 runs in phases that open at noon: siblings January 5 to 9, choice programs January 13 to 18, and general registration January 27 to February 2, 2027 (' + _a("https://www.sd42.ca/kindergarten-registration", "sd42.ca") + ').']),
    33: ("Chilliwack", ['Online registration for 2027-28 opened December 1, 2026 (' + _a("https://sd33.bc.ca/node/1288", "sd33.bc.ca") + ').']),
    67: ("Okanagan Skaha", ['Kindergarten registration for 2027-28 opens January 4, 2027, for children born in 2022 (' + _a("https://www.sd67.bc.ca/apps/pages/kindergartenregistration", "sd67.bc.ca") + ').']),
    8: ("Kootenay Lake", ['Kindergarten registration opens January 4, 2027. Apply at your catchment school before February 26, 2027 at 4 p.m. (' + _a("https://sd8.bc.ca/kindergarten", "sd8.bc.ca") + ').']),
}


METRO_SD = {35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 48}


def reg_html(dn, h=2):
    r = REG.get(int(dn)) if dn else None
    import kindergarten_hub as _KH
    _kl = _KH.district_link(dn)
    _more = (f' <a href="{_kl[0]}">All {html.escape(_kl[1])} kindergarten dates, documents and French immersion</a>.' if _kl else '')
    if not r:
        return (f'<h{h}>Kindergarten 2027-28 in {html.escape(_kl[1])}</h{h}><p>Registration dates, what to bring and how to register are on our '
                f'<a href="{_kl[0]}">{html.escape(_kl[1])} kindergarten registration page</a>, checked against the school district\'s own website.</p>') if _kl else ""
    lis = "".join(f"<li>{x}</li>" for x in r[1])
    return f'<h{h}>Kindergarten 2027-28: key dates in {html.escape(r[0])} schools</h{h}><ul class="sp-facts">{lis}</ul><p class="sp-sub">Dates come from the school district\'s website. Always confirm with the district before you apply.' + _more + (' <a href="/news/kindergarten-registration-2027-metro-vancouver-dates-by-district/">All Metro Vancouver dates</a>.' if int(dn) in METRO_SD else '') + '</p>'



NEXTREG = {41: "Burnaby kindergarten registration opens in February 2027.", 38: "Richmond's priority registration period ends January 15, 2027.",
           39: "Vancouver priority kindergarten registration closes January 31, 2027.", 43: "Coquitlam kindergarten registration is February 2 to 5, 2027.",
           36: "Surrey registration for September 2027 begins in January.", 73: "Kamloops-Thompson catchment kindergarten registration week is February 1 to 5, 2027.", 23: "Central Okanagan registration opens February 1, 2027.", 61: "Greater Victoria kindergarten registration is January 25 to 29, 2027.", 62: "Sooke regular kindergarten registration is January 25 to 29, 2027.", 67: "Okanagan Skaha kindergarten registration opens January 4, 2027.", 8: "Kootenay Lake kindergarten registration opens January 4, 2027.", 42: "Maple Ridge-Pitt Meadows general kindergarten registration is January 27 to February 2, 2027.", 45: "West Vancouver admissions open January 15, 2027."}


def main_district(lst):
    ds = [int(x["dn"]) for x in lst if x["t"] == "P" and x.get("dn")]
    return max(set(ds), key=ds.count) if ds else None


def ranked(lst):
    """Re-number a list 1..n by score (shared scores share a number)."""
    for s in lst:
        s["_k"] = 1 + sum(1 for x in lst if x["s"] > s["s"])
    return lst


METRO_BLOG = {"Vancouver", "Burnaby", "Richmond", "North Vancouver", "West Vancouver", "New Westminster", "Coquitlam", "Port Coquitlam", "Port Moody",
              "Surrey", "White Rock", "Langley", "Delta", "Maple Ridge", "Pitt Meadows"}


def area_links(c=None):
    """Links from the hub and the Metro Vancouver city pages to the two area posts on the blog."""
    a = '<a href="/blog/best-areas-to-live-metro-vancouver-elementary-schools/">Best areas in Metro Vancouver for schools</a> · '
    v = '<a href="/blog/best-vancouver-neighbourhoods-elementary-schools/">Vancouver neighbourhoods compared</a> · '
    return a + v if c in (None, "Vancouver") else a if c in METRO_BLOG else ""


def nb_links(c):
    if c != "Vancouver":
        return ""
    import schools_neighbourhoods as NB
    fs = NB.areas()
    if not fs:
        return ""
    return ('<h2>Schools by Vancouver neighbourhood</h2><p class="sp-cities">'
            + " · ".join(f'<a href="/schools/vancouver/{NB.slug(f["properties"]["name"])}/">{html.escape(f["properties"]["name"])}</a>' for f in fs) + "</p>")


def city_extras(c, lst, pub, ind, fi, reg):
    """Plain-language answers for 'best schools in <city>' searches, built only from our FSA data."""
    okp = ranked([s for s in pub if RULES.top_ok(s)])
    oki = ranked([s for s in ind if RULES.top_ok(s)])
    okf = ranked([s for s in fi if RULES.top_ok(s)])
    nm = lambda s: f'<a href="{surl(s)}">{html.escape(s["n"])}</a> ({rt(s)}/10)'
    pl = lambda s: f'{html.escape(s["n"])} ({rt(s)}/10)'
    def joined(xs, f):
        xs = [f(s) for s in xs]
        return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
    ce = html.escape(c)
    bits = []
    if okp:
        bits.append(f"the highest-rated public elementary school{'s are' if len(okp[:3]) > 1 else ' is'} {joined(okp[:3], nm)}")
    if oki:
        bits.append(f"the highest-rated private (independent) school{'s are' if len(oki[:3]) > 1 else ' is'} {joined(oki[:3], nm)}")
    intro = ""
    if bits:
        intro = (f'<p class="sp-intro">Based on the last three years of B.C.\'s Grade 4 and 7 reading and math tests (FSA), '
                 + "; ".join(bits) + f'. Every one of the {len(lst)} {ce} elementary schools with results is ranked below, with its rating out of 10 and its place among all {META["n"]:,} B.C. schools.</p>')
    priv = ""
    if len(oki) >= 2:
        priv = (f'<h2>Best private schools in {ce}</h2><p class="sp-sub">Independent schools with enough results to rank, highest rated first. Tuition and admissions differ by school, so check each school\'s page.</p>'
                + '<ol class="sp-toplist">' + "".join(f'<li>{nm(s)} <span class="sr-sub">#{s["r"]:,} in B.C.</span></li>' for s in oki[:10]) + '</ol>')
    faq = []
    best = (okp + oki)
    best = sorted(best, key=lambda s: s["r"])[:1]
    if best:
        faq.append((f"What is the best elementary school in {c}?",
                    f"By our FSA-based rating, {pl(best[0])} is the highest-rated elementary school in {c}, #{best[0]['r']:,} of {META['n']:,} in B.C. "
                    "A school's fit for your child also depends on catchment, programs and distance, so use the rating as one input."))
    if okp:
        faq.append((f"What is the best public elementary school in {c}?", f"{pl(okp[0])}, followed by {joined(okp[1:3], pl)}." if len(okp) > 2 else f"{pl(okp[0])}."))
    if oki:
        faq.append((f"What is the best private school in {c}?",
                    f"Among independent elementary schools with enough results to rank, {pl(oki[0])} is the highest rated" + (f", followed by {joined(oki[1:3], pl)}." if len(oki) > 2 else ".")))
    if fi:
        faq.append((f"Which {c} schools offer French immersion?",
                    f"{len(fi)} of the schools on this page offer French immersion" + (f"; the highest rated is {pl(okf[0])}." if okf else ".")))
    faq.append((f"How many elementary schools are in {c}?",
                f"We list {len(lst)} {c} elementary schools with FSA results: {len(pub)} public and {len(ind)} independent. Schools without published results are not ranked."))
    if reg:
        faq.append((f"When is kindergarten registration in {c}?", html.unescape(re.sub("<[^>]+>", "", reg))))
    faq.append(("How are these school rankings calculated?",
                "Each school's average Grade 4 and 7 FSA reading and math scores over the last three years are compared with the B.C. average and turned into a rating out of 10. "
                "Schools with very few students tested are listed but not ranked."))
    faq_h = f'<h2>Questions parents ask about {ce} schools</h2>' + "".join(f'<details class="sp-faq"><summary>{html.escape(q)}</summary><p>{a if "<" in a else html.escape(a)}</p></details>' for q, a in faq)
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub("<[^>]+>", "", a))}} for q, a in faq]}
    return intro, priv, faq_h, f'<script type="application/ld+json">{json.dumps(fq)}</script>\n'


def childcare_link(c):
    """Link to the matching childcare city page (Claude, Dec 22, 2026)."""
    try:
        import childcare as _CC
    except Exception:
        return ""
    if c not in _CC.CSLUG:
        return ""
    return f'<p class="sp-cities">Younger kids? <a href="/childcare/{_CC.CSLUG[c]}/">Daycares in {html.escape(c)}, including $10 a Day</a></p>'


def city_page(c):
    lst = BYCITY[c]
    pub = [s for s in lst if s["t"] == "P"]; ind = [s for s in lst if s["t"] == "I"]; fi = [s for s in lst if s["fi"]]
    top_pub = next((s for s in pub if RULES.top_ok(s)), None)
    top_fi = next((s for s in fi if RULES.top_ok(s)), None)
    dn = main_district(lst)
    reg = NEXTREG.get(dn) if dn else None
    a = lambda s: f'<a href="{surl(s)}">{html.escape(s["n"])}</a> ({rt(s)}/10)'
    summ = [f'{len(lst)} elementary school{"s" if len(lst) != 1 else ""} with test results: {len(pub)} public, {len(ind)} independent.']
    if top_pub: summ.append(f'Top public school: {a(top_pub)}.')
    if top_fi: summ.append(f'Top French immersion school: {a(top_fi)}.')
    if reg: summ.append(f'Next kindergarten date: {html.escape(reg)}')
    elif dn: summ.append(f'Kindergarten dates: check the {html.escape(next(x["d"] for x in lst if x.get("dn") and int(x["dn"]) == dn))} school district website.')
    cr_html, cr_ld = crumbs([("School rankings", "/schools/"), (c, "")])
    near = sorted((x for x in TOP_CITIES if x != c), key=lambda x: len(BYCITY[x]), reverse=True)[:12]
    others = " · ".join(f'<a href="/schools/{CSLUG[x]}/">{html.escape(x)}</a>' for x in near)
    small = any(s["ex"] < RULES.SMALL for s in lst)
    k = slug(c)
    tabs = []
    for key, label, rows in (("p", f"Public ({len(pub)})", pub), ("i", f"Independent ({len(ind)})", ind), ("a", f"All ({len(lst)})", lst)):
        if not rows:
            continue
        ok = ranked([s for s in rows if RULES.top_ok(s)]); rest = [s for s in rows if not RULES.top_ok(s)]
        tb = city_table(ok, rank="_k") if ok else ""
        if rest:
            for s in rest: s["_k"] = "–"
            tb += (f'<p class="sp-sub ct-rest">Not ranked: {len(rest)} school{"s" if len(rest) != 1 else ""} with a small sample or secondary grades</p>'
                   + city_table(rest, rank="_k"))
        tabs.append((key, label, tb))
    first = tabs[0][0]
    ex_intro, ex_priv, ex_faq, ex_ld = city_extras(c, lst, pub, ind, fi, reg)
    tab_html = "".join(f'<input type="radio" name="ct-{k}" id="ct-{k}-{key}" class="ct-r"{" checked" if key == first else ""}><label for="ct-{k}-{key}" class="ct-l">{lab}</label>' for key, lab, _ in tabs)
    panels = "".join(f'<div class="ct-p ct-p-{key}">{tb}</div>' for key, _, tb in tabs)
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>Best elementary schools in {html.escape(c)}, {NEXT}</h1>
<p class="sp-sub">{BASIS}. Updated {DATE_LABEL}.</p>
{ex_intro}
<ul class="sp-summary">{"".join(f"<li>{x}</li>" for x in summ)}</ul>{"".join(sorted({f'<p class="sp-catch"><a href="{html.escape(CATCH[str(int(x["dn"]))])}" rel="noopener" target="_blank">Find your catchment school ({html.escape(x["d"])} school district)</a></p>' for x in lst if x["t"] == "P" and x.get("dn") and str(int(x["dn"])) in CATCH}))}
<p><a class="btn" href="/schools/?city={html.escape(c).replace(" ", "+")}#tool">Map, filter and compare {html.escape(c)} schools</a></p>
{childcare_link(c)}
<h2>{"Best public schools" if first == "p" else "Schools"} in {html.escape(c)}</h2>
<p class="sp-sub">{RATING_NOTE} Switch to see independent schools, or all schools together.</p>
<div class="ct">{tab_html}{panels}</div>
{f'<p class="sp-sub">{SMALL_NOTE}</p>' if small else ''}
{ex_priv}
{"".join(sorted({reg_html(x["dn"]) for x in lst if x["t"] == "P" and x.get("dn")}))}
{remind_html(c)}
<h2>How these rankings work</h2>
<p>{RATING_NOTE} Ratings come from each school's average score on the province's Grade 4 and 7 reading and math tests (FSA) over the last three years, compared with the B.C. average. {BASIS}. Online schools are listed separately on the <a href="/schools/online/">online schools page</a>.</p>
<p class="sp-cities"><strong>More from our data:</strong> <a href="/news/best-school-districts-bc-2026-ranked-fsa/">Best school districts in B.C.</a> · {area_links(c)}<a href="/news/most-improved-elementary-schools-bc-fsa/">Most improved schools</a> · <a href="/news/kindergarten-registration-2027-bc-dates-by-school-district/">Kindergarten registration 2027 dates</a></p>
{ex_faq}
{nb_links(c)}
<h2>Other cities</h2><p class="sp-cities">{others} · <a href="/schools/#all-cities">All cities A to Z</a></p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. Not affiliated with the Fraser Institute.</small></p>
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Elementary schools in {c} ranked by FSA results",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + surl(s), "name": s["n"]} for i, s in enumerate(lst[:50], 1)]}
    title = f"Best elementary schools in {c} ({NEXT}): public and private"
    if len(title) > 66:
        title = f"Best schools in {c} {NEXT}: public and private"
    desc = f"The best elementary schools in {c} for {NEXT}, public and private, ranked by 3 years of FSA results. All {len(lst)} schools, with French immersion and kindergarten dates."
    if len(desc) > 158:
        desc = f"The best elementary schools in {c} for {NEXT}, public and private, ranked by 3 years of FSA results, with French immersion and kindergarten dates."
    desc = md(desc, 160)
    return title, desc, cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n' + ex_ld, body


HUB_FAQ = [   # Claude Dec 20: plain answers from this site's own method and guides (FAQPage JSON-LD on /schools/)
    ("How are B.C. elementary schools rated here?",
     f"We take each school's average score on the province's Grade 4 and Grade 7 reading and math tests (the FSA) over the last three school years, compare it with the B.C. average, rank all {META['n']:,} schools, and turn the rank into a rating out of 10. <a href=\"{METHOD}\">How our ratings work</a> has a worked example."),
    ("What is the FSA?",
     "The Foundation Skills Assessment is the province's reading and math test. Grade 4 and Grade 7 students in B.C. public and provincially funded independent schools write it every fall."),
    ("How do I find my catchment school?",
     "Type your home address in the search box above. Where we have the district's official catchment map, we show your catchment school. Always confirm it with the school district before you register. Our <a href=\"/schools/guides/catchment-and-cross-boundary/\">catchment guide</a> explains catchments and cross-boundary requests."),
    ("Are independent schools rated the same way?",
     "Yes. Provincially funded independent schools write the same FSA, so they're rated on the same scale as public schools. Use the Public and Independent buttons to see one type at a time."),
    ("Why do some schools have a small sample note?",
     "Fewer than 20 students wrote the tests there, so results can swing a lot from year to year. Those schools keep their rank but are kept out of the top lists."),
    ("When is kindergarten registration for September 2027?",
     "Each school district sets its own dates. Our <a href=\"/schools/guides/kindergarten-registration-bc/\">kindergarten registration guide</a> lists them by district, each linked to the district's own page."),
]
POPULAR = ["Vancouver", "Surrey", "Burnaby", "Richmond", "Coquitlam", "North Vancouver", "Victoria", "Kelowna"]


def _hub_row(s, extra=""):
    return (f'<li><a href="{surl(s)}">{html.escape(s["n"])}</a> <span class="sr-sub">{html.escape(s["c"])} · '
            f'{s["rt"]:.1f} out of 10{extra}</span></li>')


def hub_lists():
    ok = [x for x in SCHOOLS if RULES.top_ok(x) and not x["ol"] and not x["k12"]]
    pub = sorted([x for x in ok if x["t"] == "P"], key=lambda x: x["r"])[:10]
    ind = sorted([x for x in ok if x["t"] == "I"], key=lambda x: x["r"])[:10]
    import school_stats as _ST   # same list as the "Most improved" news story
    climb = "".join(f'<li><a href="{surl(r["s"])}">{html.escape(r["s"]["n"])}</a> <span class="sr-sub">{html.escape(r["s"]["c"])} · '
                    f'from {r["a"]:.1f} to {r["b"]:.1f} out of 10</span></li>' for r in _ST.improved(5)[0])
    return (f'<div class="sp-cols hub-tops"><div><h2 id="top-public">Top 10 public elementary schools in B.C.</h2><ol class="hub-list">{"".join(_hub_row(x) for x in pub)}</ol></div>'
            f'<div><h2 id="top-independent">Top 10 independent elementary schools in B.C.</h2><ol class="hub-list">{"".join(_hub_row(x) for x in ind)}</ol></div></div>'
            f'<h2 id="climbing">Most improved schools</h2><p class="sp-sub">Average rating in the first two school years of our data compared with the last two, not counting small samples. '
            f'<a href="/news/most-improved-elementary-schools-bc-fsa/">More on the most improved schools</a>.</p><ol class="hub-list">{climb}</ol>'), pub, ind


def index_page():
    def best_pub(c):
        lst = [x for x in BYCITY[c] if x["t"] == "P" and RULES.top_ok(x)]
        return min(lst, key=lambda x: x["r"]) if lst else None
    def city_li(c):
        bp = best_pub(c)
        top = f'<br><span class="sr-sub">Top public: {html.escape(bp["n"])} ({bp["rt"]:.1f})</span>' if bp else ""
        return f'<li><a href="/schools/{CSLUG[c]}/">{html.escape(c)}</a> <span class="sr-sub">{len(BYCITY[c])} schools</span>{top}</li>'
    cards = "".join(city_li(c) for c in TOP_CITIES)
    letters = {}
    for c in sorted(CITY_PAGES):
        letters.setdefault(c[0].upper(), []).append(c)
    az = "".join(f'<h3 class="sp-az-h">{L}</h3><p class="sp-az">' + " · ".join(f'<a href="/schools/{CSLUG[c]}/">{html.escape(c)}</a>' for c in cs) + "</p>" for L, cs in letters.items())
    pop = " ".join(f'<a class="sr-chip" href="/schools/{CSLUG[c]}/">{html.escape(c)}</a>' for c in POPULAR if c in CSLUG)
    tasks = (f'<ul class="hub-tasks">'
             f'<li><a href="/schools/compare/"><strong>Compare schools</strong><span>Up to 3, side by side</span></a></li>'
             f'<li><a href="/schools/kindergarten-registration/"><strong>Kindergarten 2027</strong><span>Registration dates in every district</span></a></li>'
             f'<li><a href="{METHOD}"><strong>How ratings work</strong><span>The math, with an example</span></a></li></ul>')
    lists, pub, ind = hub_lists()
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in HUB_FAQ)
    body = f"""<section class="sp-sec"><div class="wrap sp hub">
<p class="sp-crumbs">B.C. elementary school rankings {NEXT}</p>
<h1>Find a good elementary school near home</h1>
<p class="hub-trust">{META["n"]:,} B.C. schools · FSA results {_yl(META['rankyears'][0])} to {_yl(META['last'])} · Updated {DATE_LABEL} · <a href="{METHOD}">How ratings work</a></p>
{tool_html(f'<p class="hub-pop"><span>Or browse a city:</span> {pop}</p>')}
<p class="sp-sub">{WORDS_NOTE}</p>
{tasks}
{lists}
<h2 id="cities">Rankings by city</h2><ul class="sp-citylist">{cards}</ul>
<p class="sp-cities"><strong>More from our data:</strong> <a href="/news/best-school-districts-bc-2026-ranked-fsa/">Best school districts in B.C.</a> · {area_links()}<a href="/news/most-improved-elementary-schools-bc-fsa/">Most improved schools</a> · <a href="/news/kindergarten-registration-2027-bc-dates-by-school-district/">Kindergarten registration 2027 dates</a></p>
<h2 id="guides">Guides for parents</h2>
<ul class="sp-facts"><li><a href="/schools/kindergarten-registration/">Kindergarten registration in every B.C. district</a></li><li><a href="/schools/guides/french-immersion-bc/">French immersion in B.C.</a></li><li><a href="/schools/guides/catchment-and-cross-boundary/">Catchments and cross-boundary requests</a></li><li><a href="/schools/guides/how-to-tour-a-school/">How to tour a school</a></li><li><a href="/schools/guides/public-vs-independent-school-costs/">Public vs independent school costs</a></li><li><a href="{METHOD}">How our ratings work</a></li></ul>
{remind_html("your city")}
<h2 id="faq">Questions parents ask</h2>
<div class="faqs">{faq}</div>
<details class="hub-az"><summary><h2 id="all-cities">All {len(CITY_PAGES)} cities A to Z</h2></summary>
{az}
</details>
<h2>Online schools</h2>
<p>Online and distributed-learning schools take students from across B.C., so they aren't ranked within a city. <a href="/schools/online/">See all {len(ONLINE_LIST)} online schools</a>.</p>
<p><small>How the rating works: each school's average score on the province's Grade 4 and 7 reading and math tests (FSA), compared with the B.C. average over three school years. <a href="{METHOD}">More on the method</a>. Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia.</small></p>
</div></section>
"""
    cr = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "School rankings", "item": "https://nurturedbyaanchal.com/schools/"}]}
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "B.C. elementary school rankings by city",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": f"https://nurturedbyaanchal.com/schools/{CSLUG[c]}/", "name": c} for i, c in enumerate(TOP_CITIES, 1)]}
    tops = [{"@context": "https://schema.org", "@type": "ItemList", "name": nm, "itemListElement": [
        {"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + surl(x), "name": x["n"]} for i, x in enumerate(lst, 1)]}
        for nm, lst in (("Top public elementary schools in B.C. by FSA results", pub), ("Top independent elementary schools in B.C. by FSA results", ind))]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in HUB_FAQ]}
    extra = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in [cr, item] + tops + [faq_ld])
    return (f"B.C. elementary school rankings {NEXT} by city",
            md(f"Find your catchment school and compare {META['n']:,} B.C. elementary schools by FSA results over three years: ratings by city, top public and independent schools, and a map."), extra, body)


def online_page():
    lst = ranked(list(ONLINE_LIST))
    cr_html, cr_ld = crumbs([("School rankings", "/schools/"), ("Online schools", "")])
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>Online elementary schools in B.C., {NEXT}</h1>
<p class="sp-sub">{BASIS}. {RATING_NOTE}</p>
<p>Online and distributed-learning schools can teach students from anywhere in B.C., so we list them here instead of ranking them inside the city where the school's office is.</p>
{city_table(lst, rank="_k")}
{f'<p class="sp-sub">{SMALL_NOTE}</p>' if any(s["ex"] < RULES.SMALL for s in lst) else ''}
<p><a href="/schools/">Back to all school rankings</a></p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia.</small></p>
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "Online elementary schools in B.C. by FSA results",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + surl(s), "name": s["n"]} for i, s in enumerate(lst, 1)]}
    return (f"Online elementary schools in B.C. {NEXT}", md(f"{len(lst)} B.C. online and distributed-learning schools compared by FSA results from the last three years."),
            cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n', body)


DATE_LABEL = "December 16, 2026"


SCHOOL_MOD = {}
BASE_MOD = "2026-12-22"


def compare_page():
    body = f"""<section class="sp-sec"><div class="wrap sp">
<p class="sp-crumbs"><a href="/schools/">School rankings</a> › Compare</p>
<h1>Compare schools side by side</h1>
<p class="sp-sub">Pick up to 3 B.C. elementary schools. {BASIS}. {RATING_NOTE}</p>
<div class="cmp-pick"><label for="cmpQ" class="sr-lab">Add a school</label><input id="cmpQ" type="search" placeholder="Type a school name" autocomplete="off">
<ul class="cmp-res" id="cmpRes"></ul>
<p><button type="button" class="sr-chip" id="cmpNear">Show distance from me</button></p></div>
<p class="sr-count" id="cmpCount" aria-live="polite">Loading schools...</p><p class="sr-warn-soft" id="cmpMsg" aria-live="polite"></p>
<div class="cg" id="cmpGrid"></div>
<p><a href="/schools/">Search all {META["n"]:,} schools</a></p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. {EN_CREDIT}Contains information licensed under the Open Government Licence – British Columbia.</small></p>
</div></section>
<script>window.SR_DATA="/data/bc-schools-fsa.json?v={META['n']}{os.path.getmtime(os.path.join(ROOT, 'data', 'bc-schools-fsa.json')):.0f}";window.SR_EXTRA="/data/school-extra.json?v={os.path.getmtime(os.path.join(ROOT, 'data', 'school-extra.json')):.0f}";</script>
<script src="/assets/compare.js?v={os.path.getmtime(os.path.join(ROOT, 'assets', 'compare.js')):.0f}" defer></script>
"""
    return "Compare B.C. schools side by side", "Compare up to 3 B.C. elementary schools: rating, students tested, grades, size, programs and care.", '', body


def school_mod(s):
    d = [BASE_MOD, (FACTS.get(s["slug"]) or {}).get("on") or "", (SNEWS.get(s["slug"]) or {}).get("checked") or ""]
    return max(x for x in d if x)


def build_all(write, head, header, footer, tail):
    paths = []
    for s in SCHOOLS:
        SCHOOL_MOD[surl(s)] = school_mod(s)
    for c in CITY_PAGES:
        SCHOOL_MOD[f"/schools/{CSLUG[c]}/"] = max(SCHOOL_MOD[surl(s)] for s in SCHOOLS if s["c"] == c)
    SCHOOL_MOD["/schools/online/"] = max(SCHOOL_MOD[surl(s)] for s in ONLINE_LIST)
    SCHOOL_MOD["/schools/"] = max(SCHOOL_MOD.values())
    for path, (t, d, x, b) in [("/schools/", index_page()), ("/schools/online/", online_page())] + [(f"/schools/{CSLUG[c]}/", city_page(c)) for c in CITY_PAGES] + [(surl(s), school_page(s)) for s in SCHOOLS]:
        write(path, head(t, d, path, x) + header("/schools/") + b + tail + footer())
        paths.append(path)
    import schools_neighbourhoods as NB, sys as _s2
    _H = _s2.modules[__name__]
    for f in NB.areas():
        path = f"/schools/vancouver/{NB.slug(f['properties']['name'])}/"
        t_, d_, x_, b_ = NB.page(f, SCHOOLS, _H)
        write(path, head(t_, d_, path, x_) + header("/schools/") + b_ + tail + footer())
        paths.append(path)
        SCHOOL_MOD[path] = SCHOOL_MOD["/schools/vancouver/"]
    _ret = os.path.join(ROOT, "data", "schools-retired.json")   # schools that left the data keep their URL (schools_refresh.py)
    for old_slug, to in (json.load(open(_ret)) if os.path.exists(_ret) else {}).items():
        d_ = os.path.join(ROOT, "schools", old_slug); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w").write(f'<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>School rankings</title>'
            f'<link rel="canonical" href="https://nurturedbyaanchal.com{to}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head>'
            f'<body><p>This school is no longer in the provincial test results. See <a href="{to}">other schools nearby</a>.</p></body></html>')
    import school_guides as GD           # guides for parents + how ratings work (Claude, Dec 20, 2026)
    paths += GD.build(_H, write, head, header, footer, tail)
    import kindergarten_hub as KH         # kindergarten registration hub + district pages (Claude, Dec 22, 2026)
    paths += KH.build(_H, write, head, header, footer, tail)
    json.dump({s["id"]: extra_row(s) for s in SCHOOLS}, open(os.path.join(ROOT, "data", "school-extra.json"), "w"), separators=(",", ":"))
    t, d, x, b = compare_page()          # noindex, left out of the sitemap
    h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, follow">', head(t, d, "/schools/compare/", x))
    write("/schools/compare/", h + header("/schools/") + b + tail + footer())
    return paths
