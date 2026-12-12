"""Interactive B.C. school rankings page (layout 'schools' in news.py).
Data: /data/bc-schools-fsa.json, built by _tools/schools_data.py from B.C. open data (FSA + school locations)."""
import html, json, os, re
from pathlib import Path

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA = json.load(open(os.path.join(ROOT, "data", "bc-schools-fsa.json")))
META, SCHOOLS = DATA["meta"], DATA["schools"]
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
    lst = [s for s in SCHOOLS if s["c"] in METRO][:n]
    rows = "".join(f'<tr><td class="sr-rk">{i}</td>{name_cell(s)}<td>{html.escape(s["c"])}</td><td class="sr-num"><b>{rt(s)}</b></td></tr>'
                   for i, s in enumerate(lst, 1))
    return (f'<div class="sr-table-wrap"><table class="sr-table sr-simple"><thead><tr><th scope="col">Rank</th><th scope="col">School</th>'
            f'<th scope="col">City</th><th scope="col">Rating</th></tr></thead><tbody>{rows}</tbody></table></div>')


def city_table(lst, n=None):
    rows = "".join(f'<tr><td class="sr-rk">{s["cr"]}</td>{name_cell(s, " · French immersion" if s["fi"] else "")}'
                   f'<td class="sr-num">{s["r"]}/{META["n"]:,}</td><td class="sr-num"><b>{rt(s)}</b></td></tr>' for s in (lst[:n] if n else lst))
    return (f'<div class="sr-table-wrap"><table class="sr-table sr-simple"><thead><tr><th scope="col">Rank</th><th scope="col">School</th>'
            f'<th scope="col">Rank in B.C.</th><th scope="col">Rating</th></tr></thead><tbody>{rows}</tbody></table></div>')


def city_lists():
    out = []
    for c in LIST_CITIES:
        lst = [s for s in SCHOOLS if s["c"] == c]
        if not lst:
            continue
        out.append(f'<h3 class="sr-cityh" id="city-{slug(c)}">{c}</h3>' + city_table(lst, 15)
                   + f'<p class="sr-all"><a href="/schools/{slug(c)}/">See all {len(lst)} {c} schools</a></p>')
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
     "The Vancouver School Board's priority registration runs from November 1, 2026 to January 31, 2027, at your catchment school first. Families apply to district choice programs after that. Coquitlam (SD43) lists February 1 to 4, 2027. Other districts set their own dates, so check your district's site."),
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
    cities = "".join(f'<option value="{c}"{" selected" if c == "Vancouver" else ""}>{c}</option>' for c in METRO)
    return f"""<article class="sr">
<header class="sr-hero"><img src="{n['image']}" alt="{html.escape(n['image_alt'])}" fetchpriority="high"><div class="sr-hero-txt">
  <p class="sr-kicker">B.C. school rankings {yr}</p><h1>{html.escape(n['title'])}</h1>
  <p class="sr-by">By <a href="/about/" rel="author">Aanchal Bathija</a> · Updated {n['date_label']} · Data: B.C. Ministry of Education, {META['last']}</p></div>
  <p class="sr-credit">{n['credit']}</p></header>
<div class="wrap sr-wrap">
<p class="sr-lede">Every B.C. elementary school, ranked, with a <strong>rating out of 10</strong>. The ratings come from the province's own Grade 4 and 7 reading and math tests (the FSA), averaged over the last three school years, {META['rankyears'][0][:4]} to {META['last'][5:]}. 10 is the best in B.C.</p>
<p class="sr-jump">Jump to: {" · ".join(f'<a href="#city-{slug(c)}">{c}</a>' for c in LIST_CITIES)} · <a href="#tool">Search any school</a></p>

<h2 id="top">Top 20 elementary schools in Greater Vancouver, {yr}</h2>
{top_metro()}

<h2 id="cities">Rankings by city</h2>
{city_lists()}

<h2 id="search">Search any school in B.C.</h2>
<p>Type a school's name, or filter by city, public or private, and French immersion. "Near me" shows the schools closest to you.</p>
<section class="sr-tool" id="tool" aria-label="Compare B.C. elementary schools">
  <div class="sr-controls">
    <label class="sr-search"><span class="sr-vh">Search schools</span><input id="srQ" type="search" placeholder="Search a school name" autocomplete="off"></label>
    <div class="sr-row">
      <label><span class="sr-vh">City</span><select id="srCity"><option value="">All of B.C.</option><option value="metro">All Metro Vancouver</option>{cities}</select></label>
      <label><span class="sr-vh">Sort</span><select id="srSort"><option value="s">Highest rating</option><option value="near" disabled>Nearest to me</option><option value="n">A to Z</option></select></label>
    </div>
    <div class="sr-chips" role="group" aria-label="Filters">
      <button type="button" class="sr-chip" data-f="P" aria-pressed="false">Public</button>
      <button type="button" class="sr-chip" data-f="I" aria-pressed="false">Independent</button>
      <button type="button" class="sr-chip" data-f="fi" aria-pressed="false">French immersion</button>
      <button type="button" class="sr-chip sr-near" id="srNear">Near me</button>
      <button type="button" class="sr-chip" id="srMapBtn" aria-expanded="false">Show map</button>
    </div>
  </div>
  <div id="srMap" class="sr-map" hidden></div>
  <p class="sr-count" id="srCount" aria-live="polite"></p>
  <ol class="sr-list" id="srList"></ol>
  <button type="button" class="btn sr-more" id="srMore" hidden>Show more schools</button>
  <noscript><p>Turn on JavaScript to search and compare schools. The top schools in each city are listed below.</p></noscript>
  <div class="sr-cmp" id="srCmp" hidden><span id="srCmpN"></span><button type="button" class="btn" id="srCmpGo">Compare</button><button type="button" class="sr-x" id="srCmpX" aria-label="Clear comparison">Clear</button></div>
  <dialog class="sr-dlg" id="srDlg" aria-label="Compare schools"><div id="srDlgBody"></div><form method="dialog"><button class="btn">Close</button></form></dialog>
</section>

<h2 id="how">How the rating works</h2>
<p>Every year, Grade 4 and Grade 7 students in B.C. write the province's Foundation Skills Assessment (FSA) in reading and math. We compared each school's average score with the B.C. average over the last three years, ranked all {total:,} schools, and turned the rank into a rating: 10 is the top school in B.C., 5 is the middle, 0 is the bottom. Tap any school to see its actual test scores.</p>
<h2 id="limits">What test scores can't tell you</h2>
<p>The FSA measures reading, writing and math in two grades. It doesn't measure teaching quality, kindness, play, arts, sports or how a school supports kids who need extra help. Schools serving families with fewer resources, or many students learning English, can be doing great work that a single average won't show. Use these numbers as a starting point, then visit the school, talk to parents there, and ask how they support kids like yours.</p>

<h2 id="kindergarten">Kindergarten registration for September 2027</h2>
<p>In Vancouver, priority registration runs from <strong>November 1, 2026 to January 31, 2027</strong>. You register at your catchment school first, then apply to district choice programs. The <a href="https://www.vsb.bc.ca/page/5195" rel="noopener">Vancouver School Board</a> identified 14 elementary schools as full for 2026-27, and will name full schools for 2027-28 on January 31, 2027. Schools on this year's list are marked in the tool.</p>
<p>In Coquitlam, <a href="https://sd43.bc.ca/kindergarten-registration" rel="noopener">SD43</a> lists kindergarten registration for September 2027 as February 1 to 4, 2027. Other districts set their own dates, so check yours.</p>

<h2 id="faq">Questions parents ask</h2>
<div class="sr-faq">{faq}</div>

<div class="ask"><h3>Choosing a school this year?</h3><p>Tell me which neighbourhoods you're deciding between, and what matters most to your family. I read every message.</p>
  <p><a class="btn" href="https://www.instagram.com/nurturedbyaanchal/" target="_blank" rel="noopener">Follow me on Instagram</a></p></div>

<h2>Sources</h2>
<ul class="sources">{"".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(l)}</a></li>' for l, u in SOURCES)}</ul>
<p><small>Contains information licensed under the Open Government Licence – British Columbia. Calculations, rankings and any errors are ours, not the Ministry's. This page isn't affiliated with the Fraser Institute.</small></p>
</div></article>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media='all'">
<script>window.SR_DATA="/data/bc-schools-fsa.json?v={DATA['meta']['n']}{META['last'][:4]}";</script>
<script src="/assets/schools.js?v={os.path.getmtime(os.path.join(ROOT, 'assets', 'schools.js')):.0f}" defer></script>"""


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
    BYCITY.setdefault(_s["c"], []).append(_s)
CITY_PAGES = sorted([c for c, l in BYCITY.items() if len(l) >= 8], key=lambda c: -len(BYCITY[c]))
CSLUG = {c: slug(c) for c in CITY_PAGES}
SY = f'{META["last"][:4]}-{META["last"][7:]}'          # 2025-26 style label for the data year
NEXT = f'{int(META["last"][:4]) + 1}-{int(META["last"][7:]) + 1}'  # 2026-27 school year
TESTS = [("L4", "Grade 4 reading"), ("N4", "Grade 4 math"), ("L7", "Grade 7 reading"), ("N7", "Grade 7 math")]
RY = META["last"][5:]  # year the results came out, e.g. 2026
TOOL = "/news/vancouver-school-rankings-2027-bc-elementary-schools/"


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
    ys = [y for y in META["years"] if y in s["tr"]]
    if not ys:
        return ""
    data = [(int(y), year_rating(y, s["tr"][y])[1]) for y in ys]
    rs = [r for _, r in data] + [s["r"]]
    lo, hi = min(rs), max(rs)
    pad = max(20, (hi - lo) * 0.25)
    top, bot = max(1, lo - pad), hi + pad
    W, H, L, R, T, B = 460, 230, 62, 26, 34, 38
    xs = lambda i: L + (W - L - R) * (i / (len(data) - 1) if len(data) > 1 else 0.5)
    yv = lambda r: T + (H - T - B) * (r - top) / ((bot - top) or 1)
    step = max(1, round((bot - top) / 4 / 10) * 10) or 1
    ticks, t = [], (int(top) // step + 1) * step
    while t < bot:
        ticks.append(t); t += step
    grid = "".join(f'<line x1="{L}" x2="{W - R}" y1="{yv(t):.1f}" y2="{yv(t):.1f}" class="tg"/><text x="{L - 10}" y="{yv(t) + 4:.1f}" class="tl" text-anchor="end">#{t:,}</text>' for t in ticks)
    pts = " ".join(f"{xs(i):.1f},{yv(r):.1f}" for i, (_, r) in enumerate(data))
    dots = "".join(f'<circle cx="{xs(i):.1f}" cy="{yv(r):.1f}" r="5" class="td"><title>{y}: #{r:,}</title></circle>'
                   f'<text x="{xs(i):.1f}" y="{H - 12}" class="tl" text-anchor="middle">{y}</text>' for i, (y, r) in enumerate(data))
    oy = yv(s["r"])
    overall = (f'<line x1="{L}" x2="{W - R}" y1="{oy:.1f}" y2="{oy:.1f}" class="to"/>'
               f'<text x="{W - R}" y="{oy - 7:.1f}" class="tol" text-anchor="end">Overall #{s["r"]:,}</text>')
    svg = (f'<svg class="tr-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Rank in B.C. by year">{grid}'
           f'<text x="{L - 10}" y="{T - 14}" class="tl" text-anchor="end">Rank</text>'
           f'<polyline points="{pts}" class="tp"/>{dots}</svg>')
    (y0, r0), (y1, r1) = data[0], data[-1]
    nm = html.escape(s["n"])
    if len(data) == 1:
        txt = f"{nm} ranked #{r0:,} in B.C. in {y0}."
    elif r1 < r0:
        txt = f"{nm} moved up from #{r0:,} in {y0} to #{r1:,} in {y1} among B.C. elementary schools."
    elif r1 > r0:
        txt = f"{nm} went from #{r0:,} in {y0} to #{r1:,} in {y1} among B.C. elementary schools."
    else:
        txt = f"{nm} ranked #{r0:,} in B.C. in both {y0} and {y1}."
    return (f'<h2>Rank in B.C. each year</h2><p>{txt} Higher on the chart is better.</p>{svg}'
            f'<p class="tr-avg"><strong>Overall rank: #{s["r"]:,}</strong> (the last three years of scores combined, so one unusual year doesn\'t swing it). On {y1} results alone it ranked #{r1:,}.</p>'
            f'<p class="sp-sub">Each dot is that year\'s rank on its own, from the {"Grade 4 and 7" if ("L7" in s["cl"] or "N7" in s["cl"]) else "Grade 4"} reading and math tests written in the fall.</p>')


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
    return (f'<h2 id="tips">Parent tips for {html.escape(s["n"])}</h2>'
            + (shown or f'<p>No tips yet. If your child goes to {html.escape(s["n"])}, what should a new family know?</p>')
            + f'<form class="sp-tipform" onsubmit="var f=this,b=encodeURIComponent(f.tip.value+\'\\n\\nName to show: \'+(f.who.value||\'A parent\'));location.href=\'mailto:aanchal@nurturedbyaanchal.com?subject={html.escape(subj).replace(" ", "%20")}&body=\'+b;return false">'
              '<label for="tip">Your tip</label><textarea id="tip" name="tip" rows="4" required maxlength="1200" placeholder="Drop-off, before-school care, the parent community, what you wish you knew..."></textarea>'
              '<label for="who">First name to show (optional)</label><input id="who" name="who" maxlength="40" placeholder="A parent">'
              '<p class="sp-sub">Please don\'t name teachers, staff or children. Tips are read before they appear here.</p>'
              '<button class="btn" type="submit">Send my tip</button></form>')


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
        near = sorted((x for x in SCHOOLS if x is not s and x["lat"] is not None and not ONLINE.search(x["n"])), key=lambda x: km(s, x))[:6]
    nrows = "".join(f'<tr><td><a href="{surl(x)}">{html.escape(x["n"])}</a><span class="sr-sub">{pub_label(x)} · {km(s, x):.1f} km</span></td>'
                    f'<td class="sr-num">{rt(x)}/10</td><td class="sr-num">#{x["r"]} of {META["n"]:,}</td></tr>' for x in near)
    part = (f'{s["p"]}% of the {s["ex"]} students expected to write the FSA in {SY} wrote it.' if s["p"] is not None
            else f'{s["ex"]} students were expected to write the FSA in {SY}. The province hides exact participation counts for small groups.')
    if s["p"] is not None and s["p"] < 70:
        part += " With fewer students writing, the average says less about the whole school."
    small = f' Only {s["ex"]} students were expected to write, so one class can move its results a lot from year to year.' if s["ex"] < 20 else ""
    good = (f'By test results, it rates {rt(s)} out of 10 and ranks #{s["r"]:,} of {META["n"]:,} elementary schools in B.C.'
            + (f', and #{s["cr"]} of {s["cn"]} in {s["c"]}' if s.get("cn", 0) > 1 else '') + ', using the last three years of results.')
    good += " Test scores are one piece. Visit, ask how the school supports kids like yours, and talk to families there."
    faq = [(f'Is {s["n"]} a good school?', good),
           (f'Where is {s["n"]}?', (f'In {html.escape(s["c"])}, BC. Its listed address is a post office box ({html.escape(s["a"])}), so check the school website for directions.' if POBOX(s) else f'{html.escape(s["a"])}, {html.escape(s["c"])}, BC {s["pc"][:3]} {s["pc"][3:]}.')),
           *([(f'How much does {s["n"]} cost?', html.escape(next(f["text"] for f in ADM[s["slug"]]["facts"] if f["topic"] == "tuition") + " Fees change each year, so confirm with the school."))] if s["slug"] in ADM and any(f["topic"] == "tuition" for f in ADM[s["slug"]]["facts"]) else []),
           *([(f'How do I know if my home is in the {s["n"]} catchment?', f'Check your address with the {html.escape(s["d"])} school district\'s official lookup: {CATCH[str(int(s["dn"]))]}')] if catch_html(s) else []),
           (f'Does {s["n"]} offer French immersion?', "Yes, according to the province's school list." if s["fi"] else "Not according to the province's school list.")]
    cr_html, cr_ld = crumbs([("School rankings", "/schools/")] + ([(s["c"], f'/schools/{CSLUG[s["c"]]}/')] if s["c"] in CSLUG else []) + [(s["n"], "")])
    maps = f'https://www.google.com/maps/search/?api=1&query={html.escape(s["n"] + ", " + ("" if POBOX(s) else s["a"] + ", ") + s["c"] + " BC").replace(" ", "+")}'
    tags = []
    if s["fi"]: tags.append('<span class="sr-tag">French immersion</span>')
    if s["fr"]: tags.append('<span class="sr-tag">Francophone program</span>')
    if s["full"]: tags.append('<span class="sr-tag warn">VSB: full for 2026-27 kindergarten</span>')
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>{html.escape(s["n"])} ranking {NEXT}: FSA results</h1>
<p class="sp-sub">{"Independent" if s["t"] == "I" else "Public"} elementary school in {html.escape(s["c"])}{", " + html.escape(dist) if dist else ""}. {" ".join(tags)}</p>
<div class="sp-stats">
  <div><b>{rt(s)}<small>/10</small></b><span>rating</span></div>
  <div><b>#{s["r"]:,}</b><span>of {META["n"]:,} in B.C. (3 years)</span></div>
  {f'<div><b>#{s["cr"]}</b><span>of {s["cn"]} in {html.escape(s["c"])}</span></div>' if s.get("cn", 0) > 1 else ''}
</div>
{f'<p class="sp-intro">{html.escape(INTROS[s["slug"]])}</p>' if s["slug"] in INTROS else ''}
{catch_html(s)}
{reg_html(s['dn'], 3) if s['t'] == 'P' else ''}
<p>{html.escape(s["n"])} is {"an" if kind == "independent" else "a"} {kind} elementary school {"in" if POBOX(s) else "at " + html.escape(s["a"]) + " in"} {html.escape(s["c"])}. In the province's {SY} Foundation Skills Assessment (FSA), written in fall {META["last"][:4]} by {"Grade 4 and Grade 7" if ("L7" in s["cl"] or "N7" in s["cl"]) else "Grade 4"} students, its students averaged {s["cl"].get("L4", "n/a")} in Grade 4 reading and {s["cl"].get("N4", "n/a")} in Grade 4 math, against B.C. averages of {p["L4"]} and {p["N4"]}.{small}</p>
{facts_html(s)}
{news_html(s)}
<h2>How students here did on B.C.'s reading and math tests</h2>
<p>Every fall, all Grade 4 and Grade 7 students in B.C. write the same provincial reading and math tests. The scores are points, not percentages. A typical B.C. student scores around 470, so the question is how far above or below that this school's students land.</p>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">Test (fall {META["last"][:4]})</th><th scope="col">Students here averaged</th><th scope="col">All of B.C. averaged</th><th scope="col">How this school compares</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sp-sub">Within 10 points of B.C. is about average; 40 or more points is a big difference.</p>
{trend_html(s)}
<h2>How many students wrote the test</h2>
<p>{part}</p>
{f'<h2>Nearby elementary schools</h2><div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School</th><th scope="col">Rating</th><th scope="col">Rank in B.C.</th></tr></thead><tbody>{nrows}</tbody></table></div>' if nrows else ''}
<p class="sp-links"><a class="btn" href="{TOOL}#school-{s["id"]}">Compare with other schools</a> <a href="{maps}" target="_blank" rel="noopener">Map and directions</a>{f' · <a href="/schools/{CSLUG[s["c"]]}/">All schools in {html.escape(s["c"])}</a>' if s["c"] in CSLUG else ''}</p>
{'<p class="sr-warn">The Vancouver School Board listed this school as full for 2026-27 kindergarten. It names full schools for 2027-28 on January 31, 2027. Priority registration runs November 1, 2026 to January 31, 2027.</p>' if s["full"] else ''}
<h2>Questions parents ask</h2>
<div class="sr-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in faq)}</div>
{tips_html(s)}
<p><small>How we calculate this: the gap between the school's average FSA score and the B.C. average in each of the four tests, averaged over {META["rankyears"][0]} to {META["last"]}. Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. Not affiliated with the Fraser Institute. <a href="{TOOL}#how">More on the method</a>.</small></p>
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
    desc = (f'{s["n"]} ({s["c"]}) ranking {NEXT}: rated {rt(s)}/10, #{s["r"]:,} of {META["n"]:,} B.C. elementary schools by FSA results. '
            + ('Tuition and how to apply, ' if s["slug"] in ADM else ('Catchment check, ' if catch_html(s) else '')) + 'trend, nearby schools.')
    return title, desc, extra, body


def _a(u, t): return f'<a href="{u}" rel="noopener" target="_blank">{t}</a>'
# Kindergarten 2027-28 key dates by school district number, from each district's own site (checked Dec 12, 2026)
REG = {
    41: ("Burnaby", ['Registration for 2027-28, including kindergarten, opens February 1, 2027, online. Every registration received in February gets equal priority, so there is no need to apply on day one (' + _a("https://burnabyschools.ca/registration/", "burnabyschools.ca") + ').',
                     'French immersion applications are accepted in February, with a lottery in early March (' + _a("https://burnabyschools.ca/french-immersion/", "burnabyschools.ca") + ').']),
    38: ("Richmond", ['Kindergarten registration for 2027-28 opened November 1, 2026, online, for children born in 2022 (' + _a("https://sd38.bc.ca/student-registration/kindergarten-registration/", "sd38.bc.ca") + ').',
                      'Register during the priority 1 period, November 1 to January 15, for the best chance at your catchment school. Placement emails go out by February 12, 2027 (' + _a("https://sd38.bc.ca/student-registration/kindergarten-registration/", "sd38.bc.ca") + ').']),
    39: ("Vancouver", ['Priority kindergarten registration runs from November 1 to January 31. You register at your catchment school first, then you can apply for district choice programs such as French immersion (' + _a("https://www.vsb.bc.ca/page/5195", "vsb.bc.ca") + ').',
                       'Full schools for 2027-28 are decided on January 31, 2027. In 2026-27, 14 of the 87 Vancouver elementary schools were full (' + _a("https://www.vsb.bc.ca/page/5195", "vsb.bc.ca") + ').']),
    43: ("Coquitlam", ['Programs of choice (French immersion, Mandarin bilingual, Montessori) take online applications from January 7 at 9 a.m. to January 13 at 4 p.m., 2027 (' + _a("https://sd43.bc.ca/registration-information", "sd43.bc.ca") + ').',
                       'Kindergarten registration for September 2027 is February 1 to 4, 2027, by emailing your documents to your catchment school. It covers Coquitlam, Port Coquitlam, Port Moody, Anmore and Belcarra (' + _a("https://sd43.bc.ca/kindergarten-registration", "sd43.bc.ca") + ').']),
    36: ("Surrey", ['Children born in 2022 can start kindergarten in September 2027. Registration for the next school year begins in January, at your catchment school (' + _a("https://surreyschools.ca/school-registration", "surreyschools.ca") + ').',
                    'Early French immersion and other programs of choice are filled by a district lottery each February (' + _a("https://www.surreyschools.ca/page/1051/school-registration", "surreyschools.ca") + ').']),
    45: ("West Vancouver", ['The early French immersion kindergarten lottery period for 2027-28 opened October 15, 2026, with placements in early December (' + _a("https://westvancouverschools.ca/admissions/admissions-timelines/", "westvancouverschools.ca") + ').',
                            'Admissions applications for all grades open January 15, 2027 at 8 a.m. (' + _a("https://westvancouverschools.ca/admissions/admissions-timelines/", "westvancouverschools.ca") + ').']),
}


def reg_html(dn, h=2):
    r = REG.get(int(dn)) if dn else None
    if not r:
        return ""
    lis = "".join(f"<li>{x}</li>" for x in r[1])
    return f'<h{h}>Kindergarten 2027-28: key dates in {html.escape(r[0])} schools</h{h}><ul class="sp-facts">{lis}</ul><p class="sp-sub">Dates come from the school district\'s website. Always confirm with the district before you apply. <a href="/news/kindergarten-registration-2027-metro-vancouver-dates-by-district/">All Metro Vancouver dates</a>.</p>'



def city_page(c):
    lst = BYCITY[c]
    pub = [s for s in lst if s["t"] == "P"]; ind = [s for s in lst if s["t"] == "I"]; fi = [s for s in lst if s["fi"]]
    best_pub = pub[0] if pub else None
    imp = sorted([s for s in lst if s["imp"] is not None and s["ex"] >= 20], key=lambda s: -s["imp"])[:3]
    intro = (f'There are {len(lst)} elementary schools in {html.escape(c)} with {SY} Foundation Skills Assessment results: {len(pub)} public and {len(ind)} independent'
             f'{f", and {len(fi)} offer French immersion" if fi else ""}. ')
    if best_pub:
        intro += (f'The top public school by FSA results is <a href="{surl(best_pub)}">{html.escape(best_pub["n"])}</a>, '
                  f'with a rating of {rt(best_pub)} out of 10. ')

    cr_html, cr_ld = crumbs([("School rankings", "/schools/"), (c, "")])
    others = " · ".join(f'<a href="/schools/{CSLUG[x]}/">{html.escape(x)}</a>' for x in CITY_PAGES if x != c)
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>Best elementary schools in {html.escape(c)}, {NEXT}</h1>
<p class="sp-sub">Every {html.escape(c)} elementary school ranked by FSA results (last three years combined), public and independent. Updated {DATE_LABEL}.</p>{"".join(sorted({f'<p class="sp-catch"><a href="{html.escape(CATCH[str(int(x["dn"]))])}" rel="noopener" target="_blank">Find your catchment school ({html.escape(x["d"])} school district)</a></p>' for x in lst if x["t"] == "P" and x.get("dn") and str(int(x["dn"])) in CATCH}))}
<p>{intro}</p>
<p><a class="btn" href="{TOOL}?city={html.escape(c).replace(" ", "+")}">Filter, map and compare {html.escape(c)} schools</a></p>
{city_table(lst)}
{"".join(sorted({reg_html(x["dn"]) for x in lst if x["t"] == "P" and x.get("dn")}))}
<h2>How these rankings work</h2>
<p>Ratings run from 0 to 10, where 10 is the top school in B.C. They come from each school's average score on the province's Grade 4 and 7 reading and math tests (FSA) over the last three years, compared with the B.C. average.</p>
<h2>Other cities</h2><p class="sp-cities">{others}</p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. Not affiliated with the Fraser Institute.</small></p>
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Elementary schools in {c} ranked by FSA results",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + surl(s), "name": s["n"]} for i, s in enumerate(lst[:50], 1)]}
    title = f"Best elementary schools in {c} {NEXT}: FSA rankings"
    if len(title) > 60:
        title = f"Best elementary schools in {c} {NEXT}"
    desc = f"All {len(lst)} {c} elementary schools ranked by FSA results (last three years combined) vs the B.C. average, public and independent, with French immersion and trends."
    return title, desc, cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n', body


def index_page():
    cards = "".join(f'<li><a href="/schools/{CSLUG[c]}/">{html.escape(c)}</a> <span class="sr-sub">{len(BYCITY[c])} schools</span></li>' for c in CITY_PAGES)
    body = f"""<section class="sp-sec"><div class="wrap sp">
<h1>B.C. elementary school rankings {NEXT}</h1>
<p class="sp-sub">{META["n"]:,} B.C. elementary schools ranked by Foundation Skills Assessment results from the last three years, with a page for every school.</p>
<p><a class="btn" href="{TOOL}">Search, map and compare schools</a></p>
<h2>Rankings by city</h2><ul class="sp-citylist">{cards}</ul>
<p>Looking for a smaller town? Search for the school in the <a href="{TOOL}">comparison tool</a>; every school there has its own page.</p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia.</small></p>
</div></section>
"""
    return (f"B.C. elementary school rankings {NEXT} by city",
            f"Rankings of {META['n']:,} B.C. elementary schools by {SY} FSA results, by city: Vancouver, Surrey, Burnaby, Richmond, Coquitlam and more.", "", body)


DATE_LABEL = "December 4, 2026"


SCHOOL_MOD = {}
BASE_MOD = "2026-12-11"


def school_mod(s):
    d = [BASE_MOD, (FACTS.get(s["slug"]) or {}).get("on") or "", (SNEWS.get(s["slug"]) or {}).get("checked") or ""]
    return max(x for x in d if x)


def build_all(write, head, header, footer, tail):
    paths = []
    for s in SCHOOLS:
        SCHOOL_MOD[surl(s)] = school_mod(s)
    for c in CITY_PAGES:
        SCHOOL_MOD[f"/schools/{CSLUG[c]}/"] = max(SCHOOL_MOD[surl(s)] for s in SCHOOLS if s["c"] == c)
    SCHOOL_MOD["/schools/"] = max(SCHOOL_MOD.values())
    for path, (t, d, x, b) in [("/schools/", index_page())] + [(f"/schools/{CSLUG[c]}/", city_page(c)) for c in CITY_PAGES] + [(surl(s), school_page(s)) for s in SCHOOLS]:
        write(path, head(t, d, path, x) + header("/schools/") + b + tail + footer())
        paths.append(path)
    return paths
