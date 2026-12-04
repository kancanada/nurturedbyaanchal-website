"""Interactive B.C. school rankings page (layout 'schools' in news.py).
Data: /data/bc-schools-fsa.json, built by _tools/schools_data.py from B.C. open data (FSA + school locations)."""
import html, json, os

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


def row(s, rank_key="cr"):
    flags = []
    if s["fi"]: flags.append("French immersion")
    if s["full"]: flags.append("Full for 2026-27 kindergarten")
    if s["ex"] < 20: flags.append(f'Small: {s["ex"]} tested')
    f = f'<span class="sr-flags">{" · ".join(flags)}</span>' if flags else ""
    return (f'<tr><td class="sr-rk">{s[rank_key]}</td><td><a href="/schools/{s["slug"]}/" data-open="{s["id"]}">{html.escape(s["n"])}</a>'
            f'<span class="sr-sub">{pub_label(s)}{" · " + html.escape(s["c"]) if rank_key == "r" else ""}</span>{f}</td>'
            f'<td class="sr-num">{sgn(s["s"])}</td><td class="sr-num">Top {s["pct"]}%</td></tr>')


def table(rows, rank_key="cr", cap=""):
    return (f'<div class="sr-table-wrap"><table class="sr-table"><caption class="sr-cap">{cap}</caption>'
            f'<thead><tr><th scope="col">#</th><th scope="col">School</th><th scope="col">vs B.C.</th><th scope="col">In B.C.</th></tr></thead>'
            f'<tbody>{"".join(row(s, rank_key) for s in rows)}</tbody></table></div>')


def city_lists():
    out = []
    for c in LIST_CITIES:
        lst = [s for s in SCHOOLS if s["c"] == c]
        if not lst:
            continue
        pub = [s for s in lst if s["t"] == "P"][:10]
        ind = [s for s in lst if s["t"] == "I"][:5]
        body = table(pub, cap=f"Top public elementary schools in {c}, by FSA results vs the B.C. average")
        if ind:
            body += table(ind, cap=f"Top independent elementary schools in {c}")
        body += f'<p class="sr-all"><a href="/schools/{slug(c)}/">All {len(lst)} elementary schools in {c}, ranked</a></p>'
        out.append(f'<details class="sr-city" {"open" if c == "Vancouver" else ""}><summary><h3>Best elementary schools in {c} {int(META["last"][:4]) + 2}</h3>'
                   f'<span>{len(lst)} schools ranked</span></summary>{body}</details>')
    return "".join(out)


def improved():
    lst = [s for s in SCHOOLS if s["c"] in METRO and s["imp"] is not None and s["ex"] >= 20]
    lst.sort(key=lambda s: -s["imp"])
    rows = "".join(f'<tr><td class="sr-rk">{i}</td><td><a href="/schools/{s["slug"]}/" data-open="{s["id"]}">{html.escape(s["n"])}</a>'
                   f'<span class="sr-sub">{pub_label(s)} · {html.escape(s["c"])}</span></td>'
                   f'<td class="sr-num">{sgn(s["tr"][META["years"][0]])}</td><td class="sr-num">{sgn(s["tr"][META["years"][-1]])}</td></tr>'
                   for i, s in enumerate(lst[:10], 1))
    return (f'<div class="sr-table-wrap"><table class="sr-table"><caption class="sr-cap">Biggest gains in Metro Vancouver, {META["years"][0]}-{int(META["years"][0][2:]) + 1} to {META["last"]}</caption>'
            f'<thead><tr><th scope="col">#</th><th scope="col">School</th><th scope="col">{META["years"][0]}</th><th scope="col">{META["years"][-1]}</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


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
    yr = int(META["last"][:4]) + 2
    prov = META["prov"]
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in FAQ)
    cities = "".join(f'<option value="{c}"{" selected" if c == "Vancouver" else ""}>{c}</option>' for c in METRO)
    return f"""<article class="sr">
<header class="sr-hero"><img src="{n['image']}" alt="{html.escape(n['image_alt'])}" fetchpriority="high"><div class="sr-hero-txt">
  <p class="sr-kicker">B.C. school rankings {yr}</p><h1>{html.escape(n['title'])}</h1>
  <p class="sr-by">By <a href="/about/" rel="author">Aanchal Bathija</a> · Updated {n['date_label']} · Data: B.C. Ministry of Education, {META['last']}</p></div>
  <p class="sr-credit">{n['credit']}</p></header>
<div class="wrap sr-wrap">
<p class="sr-lede"><strong>Short answer:</strong> the school ranking most Vancouver parents talk about is the Fraser Institute's, and it covers all of B.C., not just Vancouver. It's built from the province's Grade 4 and 7 Foundation Skills Assessment (FSA). We took the latest government results ({META['last']}, the newest available in 2026) for {total:,} B.C. elementary schools, including {van} in Vancouver and {metro} across Metro Vancouver, and built a tool you can search, filter by city or French immersion, sort by distance from you, and compare side by side.</p>

<section class="sr-tool" id="tool" aria-label="Compare B.C. elementary schools">
  <div class="sr-controls">
    <label class="sr-search"><span class="sr-vh">Search schools</span><input id="srQ" type="search" placeholder="Search a school name" autocomplete="off"></label>
    <div class="sr-row">
      <label><span class="sr-vh">City</span><select id="srCity"><option value="">All of B.C.</option><option value="metro">All Metro Vancouver</option>{cities}</select></label>
      <label><span class="sr-vh">Sort</span><select id="srSort"><option value="s">Best results</option><option value="imp">Most improved</option><option value="near" disabled>Nearest to me</option><option value="n">A to Z</option></select></label>
    </div>
    <div class="sr-chips" role="group" aria-label="Filters">
      <button type="button" class="sr-chip" data-f="P" aria-pressed="false">Public</button>
      <button type="button" class="sr-chip" data-f="I" aria-pressed="false">Independent</button>
      <button type="button" class="sr-chip" data-f="fi" aria-pressed="false">French immersion</button>
      <button type="button" class="sr-chip sr-near" id="srNear">Near me</button>
      <button type="button" class="sr-chip" id="srMapBtn" aria-expanded="false">Map</button>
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

<h2 id="how">How to read the numbers</h2>
<p>Each school's number is how far its students' average FSA score sat above (+) or below (−) the B.C. average, averaged across the four tests (Grade 4 and Grade 7, literacy and numeracy) over the last three school years ({META['rankyears'][0]} to {META['last']}). Three years smooths out one unusual class. For scale, the B.C. average in {META['last']} was {prov['L4']} in Grade 4 literacy and {prov['N4']} in Grade 4 numeracy.</p>
<p>"Top 5% in B.C." means the school ranked in the top 5% of the {total:,} schools we could rank. Tap any school to see its four test results against the B.C. average, its five-year trend, and how many students wrote the test.</p>
<p>Students write the FSA in the fall of Grade 4 and Grade 7, so the {META['last']} results come from tests written in {TESTED}. Results don't count toward report card marks.</p>

<h2 id="cities">Best elementary schools by city, {yr}</h2>
<p>Public and independent schools are listed separately, because many independent schools set their own admission requirements, while public schools enrol the children in their catchment first.</p>
{city_lists()}

<h2 id="improved">Most improved schools in Metro Vancouver</h2>
<p>These schools moved furthest up against the B.C. average between {META['years'][0]}-{int(META['years'][0][2:]) + 1} and {META['last']}. Schools with fewer than 20 students tested are left out, since one class can swing the result.</p>
{improved()}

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
TESTS = [("L4", "Grade 4 literacy"), ("N4", "Grade 4 numeracy"), ("L7", "Grade 7 literacy"), ("N7", "Grade 7 numeracy")]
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


def school_page(s):
    p = META["prov"]
    kind = "independent" if s["t"] == "I" else "public"
    dist = f'SD{int(s["dn"])} {s["d"]}' if s["dn"] and s["t"] == "P" else ""
    rows = "".join(
        f'<tr><th scope="row">{lab}</th><td>{s["cl"][k] if k in s["cl"] else "Not reported"}</td><td>{p[k]}</td>'
        f'<td>{sgn(s["cl"][k] - p[k]) if k in s["cl"] else ""}</td></tr>' for k, lab in TESTS)
    yrs = "".join(f'<tr><th scope="row">{y}-{str(int(y) + 1)[2:]}</th><td>{sgn(s["tr"][y])}</td></tr>' for y in META["years"] if y in s["tr"])
    near = []
    if s["lat"] is not None:
        near = sorted((x for x in SCHOOLS if x is not s and x["lat"] is not None), key=lambda x: km(s, x))[:6]
    nrows = "".join(f'<tr><td><a href="{surl(x)}">{html.escape(x["n"])}</a><span class="sr-sub">{pub_label(x)} · {km(s, x):.1f} km</span></td>'
                    f'<td class="sr-num">{sgn(x["s"])}</td><td class="sr-num">Top {x["pct"]}%</td></tr>' for x in near)
    part = (f'{s["p"]}% of the {s["ex"]} students expected to write the FSA in {SY} wrote it.' if s["p"] is not None
            else f'{s["ex"]} students were expected to write the FSA in {SY}. The province hides exact participation counts for small groups.')
    if s["p"] is not None and s["p"] < 70:
        part += " With fewer students writing, the average says less about the whole school."
    small = f' Only {s["ex"]} students were expected to write, so one class can move its results a lot from year to year.' if s["ex"] < 20 else ""
    better = "above" if s["s"] >= 0 else "below"
    good = (f'By test results, yes: over the last three years its students scored {abs(round(s["s"]))} points {better} the B.C. average, '
            f'ranking in the top {s["pct"]}% of B.C. elementary schools.' if s["pct"] <= 25 else
            f'Its students scored {abs(round(s["s"]))} points {better} the B.C. average over the last three years, ranking #{s["r"]} of {META["n"]:,} schools in B.C.')
    good += " Test scores are one piece. Visit, ask how the school supports kids like yours, and talk to families there."
    faq = [(f'Is {s["n"]} a good school?', good),
           (f'Where is {s["n"]}?', f'{html.escape(s["a"])}, {html.escape(s["c"])}, BC {s["pc"][:3]} {s["pc"][3:]}.'),
           (f'Does {s["n"]} offer French immersion?', "Yes, according to the province's school list." if s["fi"] else "Not according to the province's school list.")]
    cr_html, cr_ld = crumbs([("School rankings", "/schools/")] + ([(s["c"], f'/schools/{CSLUG[s["c"]]}/')] if s["c"] in CSLUG else []) + [(s["n"], "")])
    maps = f'https://www.google.com/maps/search/?api=1&query={html.escape(s["n"] + ", " + s["a"] + ", " + s["c"] + " BC").replace(" ", "+")}'
    tags = []
    if s["fi"]: tags.append('<span class="sr-tag">French immersion</span>')
    if s["fr"]: tags.append('<span class="sr-tag">Francophone program</span>')
    if s["full"]: tags.append('<span class="sr-tag warn">VSB: full for 2026-27 kindergarten</span>')
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>{html.escape(s["n"])} ranking {RY}: FSA results</h1>
<p class="sp-sub">{"Independent" if s["t"] == "I" else "Public"} elementary school in {html.escape(s["c"])}{", " + html.escape(dist) if dist else ""}. {" ".join(tags)}</p>
<div class="sp-stats">
  <div><b>{sgn(s["s"])}</b><span>points vs the B.C. average, last 3 years</span></div>
  <div><b>#{s["r"]}</b><span>of {META["n"]:,} in B.C. (top {s["pct"]}%)</span></div>
  {f'<div><b>#{s["cr"]}</b><span>of {s["cn"]} in {html.escape(s["c"])}</span></div>' if s.get("cn", 0) > 1 else ''}
</div>
<p>{html.escape(s["n"])} is a {kind} elementary school at {html.escape(s["a"])} in {html.escape(s["c"])}. In the province's {SY} Foundation Skills Assessment (FSA), written in fall {META["last"][:4]} by Grade 4 and Grade 7 students, its students averaged {s["cl"].get("L4", "n/a")} in Grade 4 literacy and {s["cl"].get("N4", "n/a")} in Grade 4 numeracy, against B.C. averages of {p["L4"]} and {p["N4"]}.{small}</p>
<h2>{SY} results vs the B.C. average</h2>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">Test</th><th scope="col">School</th><th scope="col">B.C.</th><th scope="col">Gap</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Five-year trend</h2>
<p>How far the school's average sat above or below the B.C. average each year (all four tests combined).</p>
<div class="sp-trend">{spark_svg(s["tr"])}<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School year</th><th scope="col">Vs B.C.</th></tr></thead><tbody>{yrs}</tbody></table></div></div>
<h2>Who wrote the test</h2>
<p>{part}</p>
{f'<h2>Nearby elementary schools</h2><div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School</th><th scope="col">Vs B.C.</th><th scope="col">In B.C.</th></tr></thead><tbody>{nrows}</tbody></table></div>' if nrows else ''}
<p class="sp-links"><a class="btn" href="{TOOL}#school-{s["id"]}">Compare with other schools</a> <a href="{maps}" target="_blank" rel="noopener">Map and directions</a>{f' · <a href="/schools/{CSLUG[s["c"]]}/">All schools in {html.escape(s["c"])}</a>' if s["c"] in CSLUG else ''}</p>
{'<p class="sr-warn">The Vancouver School Board listed this school as full for 2026-27 kindergarten. It names full schools for 2027-28 on January 31, 2027. Priority registration runs November 1, 2026 to January 31, 2027.</p>' if s["full"] else ''}
<h2>Questions parents ask</h2>
<div class="sr-faq">{"".join(f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in faq)}</div>
<p><small>How we calculate this: the gap between the school's average FSA score and the B.C. average in each of the four tests, averaged over {META["rankyears"][0]} to {META["last"]}. Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. Not affiliated with the Fraser Institute. <a href="{TOOL}#how">More on the method</a>.</small></p>
</div></section>
"""
    ld_ = {"@context": "https://schema.org", "@type": "ElementarySchool", "name": s["n"],
           "address": {"@type": "PostalAddress", "streetAddress": s["a"], "addressLocality": s["c"], "addressRegion": "BC", "postalCode": s["pc"], "addressCountry": "CA"}}
    if s["lat"] is not None:
        ld_["geo"] = {"@type": "GeoCoordinates", "latitude": s["lat"], "longitude": s["lng"]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    extra = cr_ld + f'<script type="application/ld+json">{json.dumps(ld_)}</script>\n<script type="application/ld+json">{json.dumps(fq)}</script>\n'
    title = f'{s["n"]} ranking {RY}: FSA results'
    if len(title) > 60:
        title = f'{s["n"]} ranking {RY}'
    desc = (f'{s["n"]} ({s["c"]}) FSA results {SY}: {sgn(s["s"])} vs the B.C. average, #{s["r"]} of {META["n"]:,} B.C. elementary schools. '
            f'Trend, nearby schools.')
    return title, desc, extra, body


def city_page(c):
    lst = BYCITY[c]
    rows = "".join(f'<tr><td class="sr-rk">{s["cr"]}</td><td><a href="{surl(s)}">{html.escape(s["n"])}</a><span class="sr-sub">{pub_label(s)}'
                   f'{" · French immersion" if s["fi"] else ""}{" · Full 2026-27 (VSB)" if s["full"] else ""}{(" · " + str(s["ex"]) + " tested") if s["ex"] < 20 else ""}</span></td>'
                   f'<td class="sr-num">{sgn(s["s"])}</td><td class="sr-num">Top {s["pct"]}%</td></tr>' for s in lst)
    pub = [s for s in lst if s["t"] == "P"]; ind = [s for s in lst if s["t"] == "I"]; fi = [s for s in lst if s["fi"]]
    best_pub = pub[0] if pub else None
    imp = sorted([s for s in lst if s["imp"] is not None and s["ex"] >= 20], key=lambda s: -s["imp"])[:3]
    intro = (f'There are {len(lst)} elementary schools in {html.escape(c)} with {SY} Foundation Skills Assessment results: {len(pub)} public and {len(ind)} independent'
             f'{f", and {len(fi)} offer French immersion" if fi else ""}. ')
    if best_pub:
        intro += (f'The top public school by FSA results is <a href="{surl(best_pub)}">{html.escape(best_pub["n"])}</a>, '
                  f'{abs(round(best_pub["s"]))} points {"above" if best_pub["s"] >= 0 else "below"} the B.C. average over the last three years. ')
    if imp:
        intro += "Most improved since " + META["years"][0] + "-" + str(int(META["years"][0]) + 1)[2:] + ": " + ", ".join(f'<a href="{surl(s)}">{html.escape(s["n"])}</a> ({sgn(s["imp"])})' for s in imp) + "."
    cr_html, cr_ld = crumbs([("School rankings", "/schools/"), (c, "")])
    others = " · ".join(f'<a href="/schools/{CSLUG[x]}/">{html.escape(x)}</a>' for x in CITY_PAGES if x != c)
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>Best elementary schools in {html.escape(c)}, {NEXT}</h1>
<p class="sp-sub">Every {html.escape(c)} elementary school ranked by {SY} FSA results, public and independent. Updated {DATE_LABEL}.</p>
<p>{intro}</p>
<p><a class="btn" href="{TOOL}?city={html.escape(c).replace(" ", "+")}">Filter, map and compare {html.escape(c)} schools</a></p>
<div class="sr-table-wrap"><table class="sr-table"><caption class="sr-cap">{html.escape(c)} elementary schools ranked by FSA results vs the B.C. average, {META["rankyears"][0]} to {META["last"]}</caption>
<thead><tr><th scope="col">#</th><th scope="col">School</th><th scope="col">Vs B.C.</th><th scope="col">In B.C.</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>How these rankings work</h2>
<p>Each number is how far a school's average score on the province's Grade 4 and 7 Foundation Skills Assessment sat above (+) or below (−) the B.C. average, averaged over the four tests and the last three school years. Independent schools can set admission requirements, while public schools enrol children in their catchment first, so compare like with like. <a href="{TOOL}#how">Read the full method and what test scores can't tell you</a>.</p>
<h2>Other cities</h2><p class="sp-cities">{others}</p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia. Not affiliated with the Fraser Institute.</small></p>
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Elementary schools in {c} ranked by FSA results",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + surl(s), "name": s["n"]} for i, s in enumerate(lst[:50], 1)]}
    title = f"Best elementary schools in {c} {NEXT}: FSA rankings"
    if len(title) > 60:
        title = f"Best elementary schools in {c} {NEXT}"
    desc = f"All {len(lst)} {c} elementary schools ranked by {SY} FSA results vs the B.C. average, public and independent, with French immersion and trends."
    return title, desc, cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n', body


def index_page():
    cards = "".join(f'<li><a href="/schools/{CSLUG[c]}/">{html.escape(c)}</a> <span class="sr-sub">{len(BYCITY[c])} schools</span></li>' for c in CITY_PAGES)
    body = f"""<section class="sp-sec"><div class="wrap sp">
<h1>B.C. elementary school rankings {NEXT}</h1>
<p class="sp-sub">{META["n"]:,} B.C. elementary schools ranked by {SY} Foundation Skills Assessment results, with a page for every school.</p>
<p><a class="btn" href="{TOOL}">Search, map and compare schools</a></p>
<h2>Rankings by city</h2><ul class="sp-citylist">{cards}</ul>
<p>Looking for a smaller town? Search for the school in the <a href="{TOOL}">comparison tool</a>; every school there has its own page.</p>
<p><small>Source: B.C. Ministry of Education and Child Care FSA open data. Contains information licensed under the Open Government Licence – British Columbia.</small></p>
</div></section>
"""
    return (f"B.C. elementary school rankings {NEXT} by city",
            f"Rankings of {META['n']:,} B.C. elementary schools by {SY} FSA results, by city: Vancouver, Surrey, Burnaby, Richmond, Coquitlam and more.", "", body)


DATE_LABEL = "December 4, 2026"


def build_all(write, head, header, footer, tail):
    paths = []
    for path, (t, d, x, b) in [("/schools/", index_page())] + [(f"/schools/{CSLUG[c]}/", city_page(c)) for c in CITY_PAGES] + [(surl(s), school_page(s)) for s in SCHOOLS]:
        write(path, head(t, d, path, x) + header("/news/") + b + tail + footer())
        paths.append(path)
    return paths
