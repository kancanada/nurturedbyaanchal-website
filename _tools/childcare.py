"""B.C. childcare finder: /childcare/ hub, city pages and the $10 a Day list.
Data: data/childcare.json, made by _tools/childcare_refresh.py from B.C.'s open data (weekly workflow
.github/workflows/childcare-refresh.yml). Added by Claude on Dec 22, 2026 at Anuj's request (see CLAUDE-CHANGES.md).
Show only what the data says: no fees, vacancies, ratings or reviews. Family child care runs in the provider's home,
so those listings never show a street address and their map dot is rounded to about 1 km (done in childcare_refresh.py).
No page per provider: 5,700 near-identical directory pages would be thin, and half of them would be about people's homes."""
import html, json, os, re
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://nurturedbyaanchal.com"
_P = os.path.join(ROOT, "data", "childcare.json")
DATA = json.load(open(_P, encoding="utf-8")) if os.path.exists(_P) else None
esc = lambda t: html.escape(str(t or ""))

CITY_MIN = 15          # a city gets its own page at 15+ listings
HERO = ("https://commons.wikimedia.org/wiki/Special:FilePath/Children_engage_in_creative_play_with_colorful_materials_in_a_vibrant_learning_environment.jpg?width=1200",
        "Young children playing with modelling clay at small classroom tables",
        "Photo: Shixart1985, CC BY 2.0, via Wikimedia Commons")
CCFRI_URL = "https://www2.gov.bc.ca/gov/content/family-social-supports/caring-for-young-children/childcarebc-programs/child-care-fee-reduction-initiative-provider-opt-in-status/information-for-families"
TEN_FAQ_URL = "https://www2.gov.bc.ca/gov/content/family-social-supports/caring-for-young-children/childcarebc-programs/10-a-day-childcarebc-centres/faq-families"
ACCB_URL = "https://www2.gov.bc.ca/gov/content/family-social-supports/caring-for-young-children/child-care-funding/child-care-benefit"
OGL = "https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc"
AGES = [("u3", "Under 3"), ("35", "3 to 5"), ("pre", "Preschool"), ("sa", "Before and after school"), ("mx", "Mixed ages")]
AGE_LABEL = dict(AGES)
CITY_FIX = {"For St.john": "Fort St. John", "Fort St John": "Fort St. John"}
POPULAR = ["Vancouver", "Surrey", "Burnaby", "Richmond", "Coquitlam", "North Vancouver", "Victoria", "Kelowna", "Langley", "Abbotsford"]
METRO = ["Vancouver", "Burnaby", "Surrey", "Richmond", "Coquitlam", "North Vancouver", "West Vancouver", "New Westminster", "Delta",
         "Langley", "Maple Ridge", "Port Coquitlam", "Port Moody", "Pitt Meadows", "White Rock", "Aldergrove"]


def slug(t):
    t = t.lower().replace("’", "").replace("'", "").replace(".", "")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def name_ages(n):
    """Ages a centre's own name states (for example "Preschool", "Out of School Care", "Infant Toddler")."""
    n = n.lower()
    out = set()
    if re.search(r"preschool|pre-school|nursery school|junior kindergarten|\bpre-?k\b", n): out.add("pre")
    if re.search(r"out of school|out-of-school|\bosc\b|after ?school|before and after|school age|kids'? ?club|\bkidz? club", n): out.add("sa")
    if re.search(r"infant|toddler|under (3|three|36)|0 ?- ?3|<36|\(0-3|under-3", n): out.add("u3")
    if re.search(r"3 ?- ?5|30 ?mo|3 to 5", n): out.add("35")
    if re.search(r"multi-?age", n): out.add("mx")
    return out


def _prep():
    if not DATA:
        return [], {}, []
    C = DATA["centres"]
    for c in C:
        c["c"] = CITY_FIX.get(c["c"], c["c"])
        c["ages"] = sorted(set(c.get("ag", [])) | name_ages(c["n"]), key=lambda a: [k for k, _ in AGES].index(a))
    by = {}
    for c in C:
        by.setdefault(c["c"], []).append(c)
    ten_x = []
    for t in DATA.get("ten_unmatched", []):
        city = CITY_FIX.get(t["c"], t["c"]) or "Other"
        ten_x.append({**t, "c": city})
    return C, by, ten_x


CENTRES, BYCITY, TEN_X = _prep()
CITIES = sorted([c for c, l in BYCITY.items() if len(l) >= CITY_MIN], key=lambda c: (-len(BYCITY[c]), c))
CSLUG = {c: slug(c) for c in CITIES}
META = DATA["meta"] if DATA else {}
PATHS, MOD = [], {}


def _d(iso):
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%B %-d, %Y")


CHECKED = _d(META["checked"]) if META else ""


def ten_in(city):
    """$10 a Day centres in a city: matched ones (on the map) plus the gov.bc.ca list rows the map data doesn't have."""
    m = [c for c in BYCITY.get(city, []) if "d" in c]
    x = [t for t in TEN_X if t["c"] == city]
    return m, x


def spaces(d):
    if not isinstance(d, dict):
        return ""
    order = [k for k, _ in AGES]
    return " · ".join(f'{AGE_LABEL.get(k, k)}: {v}' for k, v in sorted(d.items(), key=lambda kv: order.index(kv[0]) if kv[0] in order else 9))


def school_slugs():
    """City pages that exist on the schools side, so each childcare city page can link to its schools page."""
    out = {}
    for c in CITIES:
        if os.path.exists(os.path.join(ROOT, "schools", slug(c), "index.html")) or os.path.isdir(os.path.join(ROOT, "schools", slug(c))):
            out[c] = slug(c)
    return out


# ---------- the finder data the page loads (smaller than data/childcare.json) ----------
def finder_json():
    regions = sorted({c["r"] for c in CENTRES if c.get("r")})
    ri = {u: i for i, u in enumerate(regions)}
    rows = [[c["id"], c["n"], c["t"], c["c"], c["a"], c["p"], c["lat"], c["lng"], c["ph"], c["f"], 1 if "d" in c else 0,
             " ".join(c["ages"]), ri.get(c.get("r"), -1), c.get("w", ""), spaces(c.get("d"))] for c in CENTRES]
    ten = [[t["n"], t["c"], t.get("o", ""), spaces(t.get("d"))] for t in TEN_X]
    json.dump({"m": {"checked": META["checked"], "n": len(rows)}, "r": regions, "c": rows, "x": ten},
              open(os.path.join(ROOT, "data", "childcare-finder.json"), "w"), separators=(",", ":"), ensure_ascii=False)


def _mt(*p):
    """Cache-buster from the file's content, so a rebuild with nothing new changes no page."""
    import hashlib
    try:
        return hashlib.md5(open(os.path.join(ROOT, *p), "rb").read()).hexdigest()[:8]
    except OSError:
        return "0"


def tool_html(city="", under=""):
    """Address first, like the schools hub: the map, filters and full list fold behind "See all daycares and filters"."""
    m = "".join(f'<option value="{esc(c)}"{" selected" if c == city else ""}>{esc(c)}</option>' for c in METRO if c in BYCITY)
    rest = "".join(f'<option value="{esc(c)}"{" selected" if c == city else ""}>{esc(c)}</option>' for c in sorted(BYCITY) if c not in METRO)
    ages = "".join(f'<button type="button" class="sr-chip" data-age="{k}" aria-pressed="false">{v}</button>' for k, v in AGES if k != "mx")
    allbtn = f"See all daycares in {esc(city)} and filters" if city else "See all daycares and filters"
    return f"""<section class="cc-tool" id="tool" aria-label="Find a daycare near home" data-city="{esc(city)}" data-allbtn="{allbtn}">
  <form class="sr-addr" id="ccAForm" role="search"><label for="ccA" class="sr-lab">Your home or work address</label>
    <div class="sr-addr-row"><input id="ccA" type="search" placeholder="e.g. 2550 W 10th Ave, Vancouver" autocomplete="street-address" enterkeyhint="search"><button type="submit" class="btn">Find daycare</button></div></form>
  <p class="sr-amsg" id="ccAMsg" aria-live="polite" hidden></p>
  <p class="sr-alinks"><button type="button" class="sr-link" id="ccNear">Use my location</button><a href="#ccAll" id="ccByName">Search by name</a></p>
  <p class="sr-anote">We'll show the closest licensed daycares, $10 a Day centres first, with phone numbers and how to get a spot.</p>{under}
  <div class="sr-answer cc-answer" id="ccAns" aria-live="polite" hidden></div>
  <button type="button" class="sr-allbtn" id="ccAllBtn" aria-expanded="false" aria-controls="ccAll">{allbtn}</button>
  <div id="ccAll" hidden>
  <div class="cc-filters" id="ccFilters">
    <div class="sr-row">
      <label><span class="sr-vh">City</span><select id="ccCity"><option value="">All of B.C.</option><optgroup label="Metro Vancouver">{m}</optgroup><optgroup label="All cities A to Z">{rest}</optgroup></select></label>
      <label class="cc-q"><span class="sr-vh">Name</span><input id="ccQ" type="search" placeholder="Daycare name" autocomplete="off" enterkeyhint="search"></label>
    </div>
    <div class="sr-chips" role="group" aria-label="Filters">
      <button type="button" class="sr-chip" data-f="ten" aria-pressed="false">$10 a Day</button>
      <button type="button" class="sr-chip" data-f="fee" aria-pressed="false">Fee reduction</button>
      <button type="button" class="sr-chip" data-f="G" aria-pressed="false">Centres</button>
      <button type="button" class="sr-chip" data-f="F" aria-pressed="false">In a home</button>
    </div>
    <div class="sr-chips" role="group" aria-label="Ages"><span class="cc-chiplab">Ages:</span>{ages}</div>
    <p class="cc-agenote">Most listings in B.C.'s data don't say which ages they take. An age filter shows only the ones that do, so call around too.</p>
  </div>
  <div id="ccMapWrap"><div id="ccMap" class="sr-map cc-map"><button type="button" class="sr-mapload">Loading the map...</button></div>
  <p class="sr-legend" aria-label="Map key"><span><i class="cc-k-ten"></i>$10 a Day</span><span><i class="cc-k-g"></i>Centre</span><span><i class="cc-k-f"></i>In a home (area only)</span><span><i class="me"></i>You</span></p></div>
  <p class="sr-count" id="ccCount" aria-live="polite"><b>{len(BYCITY[city]) if city else len(CENTRES):,}</b> licensed daycare listings {"in " + esc(city) if city else "in B.C."}</p>
  <ol class="cc-list" id="ccList"></ol>
  <button type="button" class="btn sr-more" id="ccMore" hidden>Show more</button>
  <div class="cc-tenx" id="ccTenX" hidden></div>
  </div>
  <noscript><p>Turn on JavaScript to search near your address. Every city is listed below.</p></noscript>
</section>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media='all'">
<script>window.CC_DATA="/data/childcare-finder.json?v={_mt('data', 'childcare-finder.json')}";window.CC_ACCB="{ACCB_URL}";window.CC_TENFAQ="{TEN_FAQ_URL}";</script>
<script src="/assets/map-base.js?v={_mt('assets', 'map-base.js')}" defer></script>
<script src="/assets/childcare.js?v={_mt('assets', 'childcare.js')}" defer></script>"""


def hero(h1, lead, crumb=""):
    return f"""<header class="cc-hero"><img src="{HERO[0]}" alt="{esc(HERO[1])}" width="1200" height="800" referrerpolicy="no-referrer">
  <div class="cc-hero-txt">{crumb}<h1>{h1}</h1><p>{lead}</p></div><p class="cc-credit">{HERO[2]}</p></header>"""


def trust(extra=""):
    return (f'<p class="hub-trust">From B.C.\'s open child care map data, checked {CHECKED} · $10 a Day list updated {esc(META.get("ten_updated", ""))}'
            f'{extra} · <a href="#about-data">About the data</a></p>')


def crumbs(items):
    h = " › ".join(f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": t, **({"item": SITE + u} if u else {})} for i, (t, u) in enumerate(items, 1)]}
    return f'<p class="sp-crumbs">{h}</p>', ld


ABOUT_DATA = f"""<h2 id="about-data">About this data</h2>
<ul class="sp-facts">
<li><strong>What's here:</strong> licensed group child care centres and licensed family child care (care in the provider's own home) from B.C.'s <a href="{{csv}}" rel="noopener" target="_blank">Child Care Map Data</a>, plus the province's <a href="{{ten}}" rel="noopener" target="_blank">$10 a Day ChildCareBC centres list</a>. The map data mostly lists providers taking part in provincial funding programs, so a few licensed providers may be missing.</li>
<li><strong>What's not here:</strong> fees, open spaces and waitlists. We don't know them, and they change every week. Call or email the provider to ask.</li>
<li><strong>Home daycares:</strong> we show the area and phone number only, never a street address, and the map dot sits about a kilometre from the home.</li>
<li><strong>$10 a Day:</strong> most $10 a Day centres aren't in the map data, so they show in a list with their licensed spaces instead of on the map.</li>
<li><strong>Updates:</strong> we check the province's files every week. Something wrong? <a href="/contact/">Tell us</a>.</li>
</ul>
<p><small>Contains information licensed under the <a href="{OGL}" rel="noopener" target="_blank">Open Government Licence – British Columbia</a>. $10 a Day centre names and spaces: Province of British Columbia, gov.bc.ca.</small></p>"""


def about_data():
    return ABOUT_DATA.replace("{csv}", META["csv_url"]).replace("{ten}", META["ten_url"])


HUB_FAQ = [
    ("How do I get a spot at a $10 a Day centre?",
     f"There's no central list to sign up for. You contact each $10 a Day centre yourself, and each centre keeps its own waitlist. The province says so on its <a href='{TEN_FAQ_URL}' rel='noopener' target='_blank'>$10 a Day questions page</a>. Many parents get on several waitlists at once."),
    ("What does \"fee reduction\" mean on a listing?",
     f'The provider takes part in B.C.\'s Child Care Fee Reduction Initiative, which lowers monthly fees. You don\'t apply, and it isn\'t based on income. The province lists the most it can lower a full-time fee, for example up to $900 a month for a child under 3 in a group centre. <a href="{CCFRI_URL}" rel="noopener" target="_blank">The province\'s fee reduction page</a> has every amount.'),
    ("Can I pay even less than the reduced fee?",
     f'Families with household income up to $111,000 can apply for the <a href="{ACCB_URL}" rel="noopener" target="_blank">Affordable Child Care Benefit</a> on top of fee reduction, according to the province.'),
    ("What's the difference between a centre and care in a home?",
     "A group centre is a licensed child care building with several staff. Licensed family child care happens in the provider's own home, with a small group of children. Both are licensed and inspected by your regional health authority."),
    ("Does this list show who has a space open?",
     "No. The province's files don't tell us about open spaces or waitlists, so we don't guess. Call the provider, ask how long the wait is, and ask what they charge after fee reduction."),
    ("How do I check a daycare's inspection reports?",
     "Each listing links to the inspection reports page of its health authority. Search the centre's name there to read recent inspections."),
]


def faq_html(items):
    return '<div class="faqs">' + "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}


def lds(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)


def city_card(c):
    l = BYCITY[c]
    g = sum(1 for x in l if x["t"] == "G"); f = len(l) - g
    tm, tx = ten_in(c)
    t = len(tm) + len(tx)
    return (f'<li><a href="/childcare/{CSLUG[c]}/"><strong>Daycares in {esc(c)}</strong>'
            f'<span>{g} centre{"s" if g != 1 else ""} · {f} in a home{f" · {t} at $10 a Day" if t else ""}</span></a></li>')


STEPS = [
    ("Start early", "Many parents join waitlists while pregnant or soon after the birth. Each centre keeps its own list."),
    ("Make a short list", "Search near home and near work. Add a few centres and a few licensed home daycares."),
    ("Call and ask", "Ask how long the wait is, what the monthly fee is after fee reduction, and which ages they take."),
    ("Check inspections", "Read the health authority's inspection reports for each place on your list."),
    ("Ask about savings", "Ask whether the provider is a $10 a Day centre or takes fee reduction, and check the Affordable Child Care Benefit."),
]


def steps_html():
    return '<ol class="cc-steps">' + "".join(f"<li><strong>{esc(t)}</strong><span>{esc(d)}</span></li>" for t, d in STEPS) + "</ol>"


def hub():
    ten_total = META.get("ten", 0)
    g = sum(1 for c in CENTRES if c["t"] == "G"); f = len(CENTRES) - g
    pop = " ".join(f'<a class="sr-chip" href="/childcare/{CSLUG[c]}/">{esc(c)}</a>' for c in POPULAR if c in CSLUG)
    cards = "".join(city_card(c) for c in CITIES[:24])
    letters = {}
    for c in sorted(CITIES):
        letters.setdefault(c[0].upper(), []).append(c)
    az = "".join(f'<h3 class="sp-az-h">{L}</h3><p class="sp-az">' + " · ".join(f'<a href="/childcare/{CSLUG[c]}/">{esc(c)}</a>' for c in cs) + "</p>" for L, cs in letters.items())
    cr_h, cr_ld = crumbs([("Child care", "")])
    body = f"""{hero("Find a daycare near home", f"{len(CENTRES):,} licensed daycares, preschools and home daycares across B.C., from the province's own data.", '<p class="cc-kicker">B.C. daycare finder</p>')}
<section class="sp-sec"><div class="wrap sp hub cc">
{trust()}
{tool_html(under=f'<p class="hub-pop"><span>Or browse a city:</span> {pop}</p>')}
<div class="cc-stats"><div><b>{g:,}</b><span>group centres</span></div><div><b>{f:,}</b><span>home daycares</span></div><div><b>{ten_total}</b><span>$10 a Day centres</span></div></div>
<ul class="hub-tasks">
<li><a href="/childcare/10-a-day-centres/"><strong>$10 a Day centres</strong><span>All {ten_total}, by city, with their spaces</span></a></li>
<li><a href="/schools/"><strong>Schools next</strong><span>Find your catchment school</span></a></li>
<li><a href="/schools/guides/kindergarten-registration-bc/"><strong>Kindergarten 2027</strong><span>Registration dates by district</span></a></li></ul>
<h2 id="steps">How to find a daycare spot</h2>
{steps_html()}
<h2 id="cities">Daycares by city</h2>
<ul class="cc-cities">{cards}</ul>
<details class="hub-az"><summary><h2 id="all-cities">All {len(CITIES)} cities A to Z</h2></summary>
{az}
<p>Smaller towns are in the search above: pick "All of B.C." and type the town in the name box, or use your address.</p>
</details>
<h2 id="faq">Questions parents ask</h2>
{faq_html(HUB_FAQ)}
{about_data()}
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "Daycares in B.C. by city", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{SITE}/childcare/{CSLUG[c]}/", "name": f"Daycares in {c}"} for i, c in enumerate(CITIES, 1)]}
    title = "Daycare finder for B.C.: daycares and $10 a Day child care near you"
    desc = f"Find a daycare near you: {len(CENTRES):,} licensed daycares, preschools and home daycares in B.C. on a map, with $10 a Day child care and fee reduction, by city."
    return title, desc, lds(cr_ld, item, faq_ld(HUB_FAQ)) + f'<meta property="og:image" content="{HERO[0]}">\n', body


def centre_li(c):
    tags = []
    if "d" in c: tags.append('<span class="cc-b cc-b-ten">$10 a Day</span>')
    if c["f"]: tags.append('<span class="cc-b">Fee reduction</span>')
    tags.append(f'<span class="cc-b cc-b-t">{"In a home" if c["t"] == "F" else "Centre"}</span>')
    where = esc(c["a"]) if c["a"] else f'Near {esc(c["p"])}' if c["p"] else esc(c["c"])
    ages = f'<span class="cc-ages">Ages: {", ".join(AGE_LABEL[a] for a in c["ages"])}</span>' if c["ages"] else ""
    ph = f' · <a href="tel:{re.sub(r"[^0-9+]", "", c["ph"])}">{esc(c["ph"])}</a>' if c["ph"] else ""
    return f'<li><strong>{esc(c["n"])}</strong> {"".join(tags)}<br><span class="cc-where">{where}{ph}</span>{(" " + ages) if ages else ""}</li>'


# ---------- local substance for each city page (Dec 22, 2026: "nothing thin") ----------
AUTH_NAME = {
    "https://inspections.vch.ca/": "Vancouver Coastal Health",
    "https://www.healthspace.ca/fha/childcare": "Fraser Health",
    "https://inspections.myhealthdepartment.com/island-health/program-ccfl": "Island Health",
    "https://hedgehogportal.interiorhealth.ca/ChildCare/Map": "Interior Health",
    "https://www.healthspace.ca/Clients/NHA/NHA_Website.nsf/CCFL-Frameset": "Northern Health",
}
_SCH = None


def _schools():
    global _SCH
    if _SCH is None:
        try:
            _SCH = json.load(open(os.path.join(ROOT, "data", "bc-schools-fsa.json")))["schools"]
        except (OSError, KeyError, ValueError):
            _SCH = []
    return _SCH


def kg_page(city):
    """The kindergarten registration page for the school district most of the city's public schools belong to."""
    from collections import Counter
    dn = Counter(s["dn"] for s in _schools() if s.get("c") == city and s.get("t") == "P" and s.get("dn"))
    if not dn:
        return ""
    n = int(dn.most_common(1)[0][0])
    base = os.path.join(ROOT, "schools", "kindergarten-registration")
    try:
        for d in os.listdir(base):
            if d.endswith(f"-sd{n}") and os.path.isdir(os.path.join(base, d)):
                return f"/schools/kindergarten-registration/{d}/"
    except OSError:
        pass
    return ""


def centroid(city):
    l = BYCITY[city]
    return sum(c["lat"] for c in l) / len(l), sum(c["lng"] for c in l) / len(l)


def nearby(city, k=6):
    import math
    a = centroid(city)
    def dkm(b):
        return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 111 * math.cos(math.radians(a[0])))
    return sorted((c for c in CITIES if c != city), key=lambda c: dkm(centroid(c)))[:k]


def join_and(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def space_words(sp):
    w = {"u3": "for under-3s", "35": "for ages 3 to 5", "pre": "preschool spaces", "sa": "before and after school spaces", "mx": "mixed-age spaces"}
    keys = [k for k, _ in AGES if sp.get(k)]
    bits = [f"{sp[k]:,} {w[k]}" for k in keys]
    if bits and keys[0] in ("u3", "35"):
        bits[0] = bits[0].replace(" for", " spaces for", 1)
    return join_and(bits) if bits else "licensed spaces"


def city_local(city, g, f, tm, tx, fee):
    """Facts only from B.C.'s files: counts, postal areas, $10 a Day spaces and operators, the inspecting authority."""
    from collections import Counter
    l = BYCITY[city]; n = len(l)
    bc_fee = round(100 * sum(1 for c in CENTRES if c["f"]) / len(CENTRES))
    out, faq = [], []
    facts = [f'<li><strong>Licensed places:</strong> {len(g)} group centre{"s" if len(g) != 1 else ""} and {len(f)} licensed home daycare{"s" if len(f) != 1 else ""} '
             f'in B.C.\'s data for {esc(city)}, checked {CHECKED}. That\'s {n / len(CENTRES) * 100:.1f}% of the {len(CENTRES):,} listings in the province.</li>',
             f'<li><strong>Fee reduction:</strong> {fee} of the {n} ({round(100 * fee / n)}%) take part, compared with {bc_fee}% across B.C.</li>']
    sp = Counter()
    for c in tm:
        sp.update(c.get("d") or {})
    for t in tx:
        sp.update(t.get("d") or {})
    if tm or tx:
        facts.append(f'<li><strong>$10 a Day:</strong> {len(tm) + len(tx)} centre{"s" if len(tm) + len(tx) != 1 else ""} on the province\'s list, with {space_words(sp)} licensed between them. '
                     + (f'{len(tm)} of them {"is" if len(tm) == 1 else "are"} in the map data with an address; the rest are listed by name below.</li>' if tm
                        else 'None of them is in the map data yet, so they\'re listed by name below.</li>'))
        faq.append((f"How many $10 a Day spaces are there for babies and toddlers in {city}?",
                    f"The province's $10 a Day list shows {sp.get('u3', 0):,} licensed spaces for children under 3 across {len(tm) + len(tx)} centre{'s' if len(tm) + len(tx) != 1 else ''} in {city}, "
                    f"updated {META.get('ten_updated', '')}. Licensed spaces aren't open spaces, so ask each centre about its waitlist."))
    named = Counter(a for c in l for a in c["ages"])
    if named:
        word = {"pre": ("runs a preschool", "run a preschool"), "sa": ("offers before and after school care", "offer before and after school care"),
                "u3": ("takes under-3s", "take under-3s"), "35": ("takes ages 3 to 5", "take ages 3 to 5")}
        bits = [f"{named[k]} {word[k][0 if named[k] == 1 else 1]}" for k in ("pre", "sa", "u3", "35") if named.get(k)]
        if bits:
            facts.append(f'<li><strong>Ages:</strong> B.C.\'s file doesn\'t list ages for most places. Going by their names, {join_and(bits)}. Call the rest to ask.</li>')
    auth = Counter(c.get("r") for c in l if c.get("r")).most_common(1)
    if auth and auth[0][0] in AUTH_NAME:
        u = auth[0][0]
        facts.append(f'<li><strong>Inspections:</strong> {AUTH_NAME[u]} licenses and inspects child care in {esc(city)}. '
                     f'<a href="{u}" rel="noopener nofollow" target="_blank">Its inspection site</a> lets you search a daycare by name.</li>')
        faq.append((f"Who inspects daycares in {city}?",
                    f"{AUTH_NAME[u]}, the regional health authority, licenses and inspects child care in {city}. Search a daycare's name on its inspection site to read recent reports."))
    out.append(f'<h2 id="glance">Daycare in {esc(city)} at a glance</h2><ul class="sp-facts">{"".join(facts)}</ul>')
    # postal areas
    fsa = {}
    for c in l:
        k = (c["p"] or "")[:3].upper()
        if len(k) == 3:
            row = fsa.setdefault(k, [0, 0, 0])
            row[0 if c["t"] == "G" else 1] += 1
            if "d" in c:
                row[2] += 1
    if len(fsa) >= 2:
        top = sorted(fsa.items(), key=lambda kv: -(kv[1][0] + kv[1][1]))[:12]
        rows = "".join(f'<tr><th scope="row">{k}</th><td>{v[0]}</td><td>{v[1]}</td></tr>' for k, v in top)
        more = f'<p class="cc-agenote">Showing the {len(top)} busiest of {len(fsa)} postal areas.</p>' if len(fsa) > len(top) else ""
        out.append(f'<h2 id="areas">Where the daycares are in {esc(city)}</h2>'
                   f'<p>Listings by postal area, the first three characters of the postal code. Your own postal code starts the same way. '
                   f'Home daycares count in the area they list.</p><table class="cc-areas"><thead><tr><th scope="col">Postal area</th><th scope="col">Centres</th><th scope="col">In a home</th></tr></thead><tbody>{rows}</tbody></table>{more}')
        t3 = ", ".join(f"{k} ({v[0] + v[1]})" for k, v in top[:3])
        faq.append((f"Which parts of {city} have the most daycares?",
                    f"By postal area, the most listings in B.C.'s data are in {t3}. Search your own address on this page to see the closest ones."))
    # waitlists, with the real names of the biggest $10 a Day programs
    big = sorted([(c["n"], (c.get("d") or {}).get("u3", 0)) for c in tm] + [(t["n"], (t.get("d") or {}).get("u3", 0)) for t in tx], key=lambda x: -x[1])
    big = [b for b in big if b[1] > 0][:3]
    wl = [f"<li>Each of the {n} places here keeps its own waitlist. B.C. has no central list, even for $10 a Day centres.</li>",
          "<li>Join several lists at once. Many parents add places near work as well as near home.</li>"]
    if big:
        wl.append("<li>The $10 a Day centres here with the most licensed spaces for under-3s are " + ", ".join(f"{esc(nm)} ({v})" for nm, v in big) + ".</li>")
    if fee:
        wl.append(f"<li>{fee} places here take fee reduction, which lowers the monthly fee without an application. Ask each one what it charges after the reduction.</li>")
    out.append(f'<h2 id="waitlists">How to get a daycare spot in {esc(city)}</h2><ul class="sp-facts">{"".join(wl)}</ul>')
    return "".join(out[:-1]), out[-1], faq


def city_page(city, schools):
    l = BYCITY[city]
    g = [c for c in l if c["t"] == "G"]; f = [c for c in l if c["t"] == "F"]
    tm, tx = ten_in(city)
    fee = sum(1 for c in l if c["f"])
    s = CSLUG[city]
    cr_h, cr_ld = crumbs([("Child care", "/childcare/"), (city, "")])
    ten_rows = "".join(f'<li><strong>{esc(c["n"])}</strong>{(" · " + esc(c["a"])) if c["a"] else ""}<br><span class="cc-where">{esc(spaces(c.get("d")))}</span></li>' for c in tm)
    ten_rows += "".join(f'<li><strong>{esc(t["n"])}</strong>{(" · " + esc(t["o"])) if t.get("o") else ""}<br><span class="cc-where">{esc(spaces(t.get("d")))}</span></li>' for t in tx)
    ten_block = (f'<h2 id="ten">$10 a Day daycares in {esc(city)}</h2><p>{len(tm) + len(tx)} centre{"s" if len(tm) + len(tx) != 1 else ""} on the province\'s list, with licensed spaces by age. '
                 f'Contact each centre to join its waitlist.</p><ul class="cc-ten">{ten_rows}</ul>') if (tm or tx) else (
                 f'<h2 id="ten">$10 a Day centres in {esc(city)}</h2><p>The province\'s list has no $10 a Day centre in {esc(city)} right now. '
                 f'Most places here take <a href="#faq">fee reduction</a> instead. <a href="/childcare/10-a-day-centres/">See every $10 a Day centre in B.C.</a></p>')
    sch = schools.get(city)
    links = [f'<li><a href="/schools/{sch}/"><strong>Schools in {esc(city)}</strong><span>Ratings and catchment schools</span></a></li>'] if sch else []
    try:   # Dec 22, 2026: link the city's walk-in clinic page (see _tools/doctors.py)
        import doctors as _dr
        if _dr.city_page_slug(city):
            links.append(f'<li><a href="/doctors/{_dr.city_page_slug(city)}/"><strong>Walk-in clinics in {esc(city)}</strong><span>Clinics, hours and how to get a family doctor</span></a></li>')
    except ImportError:
        pass
    kg = kg_page(city)
    links += [f'<li><a href="{kg or "/schools/kindergarten-registration/"}"><strong>Kindergarten 2027</strong><span>{"Registration dates for your district" if kg else "Registration dates by district"}</span></a></li>',
              '<li><a href="/childcare/10-a-day-centres/"><strong>All $10 a Day centres</strong><span>Every city in B.C.</span></a></li>']
    near = nearby(city)
    local, wait, lfaq = city_local(city, g, f, tm, tx, fee)
    faq = [
        (f"How many daycares are in {city}?",
         f"B.C.'s open data lists {len(g)} licensed group centre{'s' if len(g) != 1 else ''} and {len(f)} licensed home daycare{'s' if len(f) != 1 else ''} in {city}, checked {CHECKED}. {fee} of them take part in fee reduction."),
        (f"Are there $10 a Day daycares in {city}?",
         (f"Yes. The province lists {len(tm) + len(tx)} $10 a Day centre{'s' if len(tm) + len(tx) != 1 else ''} in {city}. Each one keeps its own waitlist, so contact them directly." if (tm or tx)
          else f"Not on the province's list right now. Fee reduction lowers fees at most other licensed places.")),
    ] + lfaq + [HUB_FAQ[4], HUB_FAQ[1]]
    body = f"""{hero(f"Daycares in {esc(city)}", f"{len(g)} daycares and preschools, {len(f)} home daycares{f' and {len(tm) + len(tx)} $10 a Day centres' if (tm or tx) else ''}, on a map.", cr_h)}
<section class="sp-sec"><div class="wrap sp hub cc">
{trust()}
{tool_html(city)}
<div class="cc-stats"><div><b>{len(g)}</b><span>group centres</span></div><div><b>{len(f)}</b><span>home daycares</span></div><div><b>{len(tm) + len(tx)}</b><span>$10 a Day centres</span></div><div><b>{fee}</b><span>with fee reduction</span></div></div>
<ul class="hub-tasks">{"".join(links)}</ul>
{local}
{ten_block}
<h2 id="all">Every listing in {esc(city)}</h2>
<details class="cc-all" open><summary>Child care centres ({len(g)})</summary><ul class="cc-plain">{"".join(centre_li(c) for c in g)}</ul></details>
<details class="cc-all"><summary>Care in a home ({len(f)})</summary><p class="cc-agenote">Licensed family child care runs in the provider's home, so we show the area, not the street address.</p><ul class="cc-plain">{"".join(centre_li(c) for c in f)}</ul></details>
{wait}
<h3 id="steps">Five steps parents take</h3>
{steps_html()}
<h2 id="faq">Questions parents ask</h2>
{faq_html(faq)}
<p class="sp-cities"><strong>Nearby:</strong> {" · ".join(f'<a href="/childcare/{CSLUG[c]}/">{esc(c)}</a>' for c in near)} · <a href="/childcare/">All of B.C.</a></p>
{about_data()}
</div></section>
"""
    items = [{"@type": "ListItem", "position": i, "item": {"@type": "ChildCare", "name": c["n"],
              "address": {"@type": "PostalAddress", "streetAddress": c["a"], "addressLocality": city, "postalCode": c["p"], "addressRegion": "BC", "addressCountry": "CA"},
              **({"telephone": c["ph"]} if c["ph"] else {}), "geo": {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lng"]}}}
             for i, c in enumerate(g[:100], 1)]
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Licensed child care centres in {city}", "numberOfItems": len(g), "itemListElement": items}
    title = f"Daycares in {city}: child care centres and $10 a Day"
    desc = f"Find a daycare in {city}: {len(g)} licensed daycares and preschools and {len(f)} home daycares on a map, with $10 a Day child care and fee reduction, from B.C.'s open data."
    return title, desc, lds(cr_ld, item, faq_ld(faq)), body


def ten_glance(cities):
    """Province-wide facts from the $10 a Day list itself: spaces by age, who runs the centres, where the under-3 spaces are."""
    from collections import Counter
    rows = [c for c in CENTRES if "d" in c] + TEN_X
    sp, ops, u3 = Counter(), Counter(), Counter()
    for r in rows:
        sp.update(r.get("d") or {})
        if r.get("o"):
            ops[r["o"]] += 1
        u3[r["c"]] += (r.get("d") or {}).get("u3", 0)
    total = sum(sp.values())
    top = [f"{esc(c)} ({v:,})" for c, v in u3.most_common(5) if v]
    OPS = {"not-for-profit society": ("not-for-profit society", "not-for-profit societies"), "public post-secondary institution": ("college or university", "colleges and universities"),
           "corporation/limited company": ("company", "companies"), "sole proprietor": ("sole proprietor", "sole proprietors")}
    opl = [f"{v} {OPS.get(o.lower(), (o.lower(), o.lower()))[0 if v == 1 else 1]}" for o, v in ops.most_common(4)]
    facts = [f"<li><strong>Spaces:</strong> {total:,} licensed spaces across {len(rows)} centres in {len(cities)} communities: {space_words(sp)}.</li>"]
    if top:
        facts.append(f"<li><strong>Most spaces for under-3s:</strong> {join_and(top)}.</li>")
    if opl:
        facts.append(f"<li><strong>Who runs them:</strong> {join_and(opl)}, going by the province's list.</li>")
    return f'<h2 id="glance">$10 a Day in B.C. at a glance</h2><ul class="sp-facts">{"".join(facts)}</ul>'


def ten_page():
    cities = {}
    for c in CENTRES:
        if "d" in c:
            cities.setdefault(c["c"], []).append((c["n"], c.get("o", ""), spaces(c.get("d")), c["a"]))
    for t in TEN_X:
        cities.setdefault(t["c"], []).append((t["n"], t.get("o", ""), spaces(t.get("d")), ""))
    order = sorted(cities, key=lambda c: (-len(cities[c]), c))
    jump = " ".join(f'<a class="sr-chip" href="#c-{slug(c)}">{esc(c)} ({len(cities[c])})</a>' for c in order[:12])
    secs = ""
    for c in sorted(cities):
        rows = "".join(f'<li><strong>{esc(n)}</strong>{(" · " + esc(a)) if a else ""}<br><span class="cc-where">{esc(s)}{(" · " + esc(o)) if o else ""}</span></li>' for n, o, s, a in sorted(cities[c]))
        link = f' <a class="cc-more" href="/childcare/{CSLUG[c]}/">All child care in {esc(c)}</a>' if c in CSLUG else ""
        secs += f'<h3 id="c-{slug(c)}">{esc(c)}{link}</h3><ul class="cc-ten">{rows}</ul>'
    n = sum(len(v) for v in cities.values())
    faq = [HUB_FAQ[0], ("Who can use a $10 a Day centre?",
            f'Any family with a child enrolled at the centre. The province says there are no restrictions based on citizenship, and providers, not parents, apply to join the program (<a href="{TEN_FAQ_URL}" rel="noopener" target="_blank">province\'s questions page</a>).'),
           HUB_FAQ[2]]
    cr_h, cr_ld = crumbs([("Child care", "/childcare/"), ("$10 a Day centres", "")])
    body = f"""{hero("$10 a Day daycares in B.C.", f"All {n} centres on the province's list, by city, with their licensed spaces for each age group.", cr_h)}
<section class="sp-sec"><div class="wrap sp hub cc">
<p class="hub-trust">From the province's $10 a Day ChildCareBC centres list, updated {esc(META.get("ten_updated", ""))} · Checked {CHECKED}</p>
<p>There's no central waitlist. To get a spot, contact each centre and ask to join its waitlist. Spaces are the centre's licensed spaces, not open spots.</p>
<p class="hub-pop"><span>Jump to:</span> {jump}</p>
{ten_glance(cities)}
<h2 id="by-city">Every $10 a Day centre, by city</h2>
{secs}
<h2 id="faq">Questions parents ask</h2>
{faq_html(faq)}
<p><a class="btn" href="/childcare/">Search all child care on the map</a></p>
{about_data()}
</div></section>
"""
    title = "$10 a Day daycares in B.C.: the full list of child care centres by city"
    desc = f"All {n} $10 a Day ChildCareBC centres by city, with licensed spaces for under 3, 3 to 5 and school age, and how to join each centre's waitlist."
    return title, desc, lds(cr_ld, faq_ld(faq)), body


CSS_LINK = lambda: f'<link rel="stylesheet" href="/assets/childcare.css?v={_mt("assets", "childcare.css")}">\n'


def build_all(write, head, header, footer):
    if not DATA:
        return []
    finder_json()
    schools = school_slugs()
    pages = [("/childcare/", hub()), ("/childcare/10-a-day-centres/", ten_page())] + [(f"/childcare/{CSLUG[c]}/", city_page(c, schools)) for c in CITIES]
    for path, (t, d, x, b) in pages:
        write(path, head(t, d, path, CSS_LINK() + x) + header("/childcare/") + b + footer())
        PATHS.append(path)
        MOD[path] = META["checked"]
    return PATHS
