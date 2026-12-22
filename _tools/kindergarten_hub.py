"""B.C. kindergarten registration hub: /schools/kindergarten-registration/ and one page per school district.
Added by Claude (website-designer channel) on Dec 22, 2026, at Anuj's request. See CLAUDE-CHANGES.md.

Data: _tools/kindergarten_districts.json, one entry per district, read from each district's own website
(and gov.bc.ca). Every fact has the exact page it came from. Every date carries "school_year":
"2027-28" (for September 2027) or "2026-27" (last year's, shown with a clear label). Never add a date that
the district's own page doesn't give. "status" says how far the district has got:
  posted     2027-28 kindergarten dates are on the district's site
  partial    some 2027-28 dates (often French immersion) but not regular kindergarten registration
  last_year  only last year's dates are posted
  none       no dates posted
To refresh a district: read its pages, update its entry and "checked", then build. The January refresh
list is in _tools/kindergarten_refresh.md.
"""
import html, json, re
from datetime import date
from pathlib import Path

esc = lambda t: html.escape(str(t or ""))
DATA = json.load(open(Path(__file__).parent / "kindergarten_districts.json", encoding="utf-8"))
BASE = "/schools/kindergarten-registration/"
PUBLISHED = "2026-12-22"
GOV_K = "https://www2.gov.bc.ca/gov/content/education-training/k-12/support/full-day-kindergarten"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

REGIONS = [
    ("Metro Vancouver", [39, 41, 38, 36, 43, 37, 35, 40, 44, 45, 42]),
    ("Fraser Valley", [34, 33, 75, 78]),
    ("Sea to Sky and the Sunshine Coast", [48, 46, 47, 49]),
    ("Vancouver Island and the Gulf Islands", [61, 63, 62, 68, 79, 71, 72, 69, 70, 64, 85, 84]),
    ("Thompson and Okanagan", [23, 73, 22, 67, 83, 53, 58, 74, 19]),
    ("Kootenays", [5, 6, 8, 20, 10, 51]),
    ("Northern B.C.", [57, 27, 28, 59, 60, 54, 91, 82, 52, 81, 50, 92, 87]),
    ("French-language schools (whole province)", [93]),
]

# Freely licensed photos (Wikimedia Commons, credited on the page), the same ones the news hub uses for kindergarten stories
_C = "https://commons.wikimedia.org/wiki/Special:FilePath/"
PHOTOS = [
    (_C + "Children_engage_in_creative_play_with_colorful_materials_in_a_vibrant_learning_environment.jpg?width=1200",
     "Young children playing with modelling clay at small classroom tables", "Photo: Shixart1985, CC BY 2.0, via Wikimedia Commons"),
    (_C + "Child_and_adult_play_with_picture_cards_on_a_classroom_rug.jpg?width=1200",
     "A young child and an adult playing with picture cards on a classroom rug", "Photo: Shixart1985, CC BY 2.0, via Wikimedia Commons"),
    (_C + "A_single_mother_reading_a_book_to_her_two_children_(P055043-925678).jpg?width=1200",
     "A mother reading a book with her two children on a sofa", "Photo: Oscar del Pozo / European Commission, CC BY 4.0, via Wikimedia Commons"),
]

STATUS = {
    "posted": ("2027 dates posted", "ok"),
    "partial": ("Some 2027 dates posted", "part"),
    "last_year": ("Only last year's dates so far", "wait"),
    "none": ("Dates not posted yet", "wait"),
}

BY = {d["dn"]: d for d in DATA}


THIN_WORDS = 150   # district-specific words below this -> noindex, left out of the sitemap and hub list until refreshed


def substance(d):
    """Words of district-specific facts on the page (dates + every fact list)."""
    w = sum(len(x["text"].split()) for x in d["dates"] if x.get("text"))
    for k in ("eligibility", "how", "documents", "catchment", "french", "notes"):
        w += sum(len((i.get("text") or "").split()) for i in d.get(k) or [])
    return w


def is_thin(d):
    return substance(d) < THIN_WORDS


def slug_of(d):
    if d["dn"] == 93:
        return "csf-french-language-schools-sd93"
    s = re.sub(r"[^a-z0-9]+", "-", d["name"].lower().replace("'", "")).strip("-")
    return f"{s}-sd{d['dn']}"


def url_of(d):
    return f"{BASE}{slug_of(d)}/"


def short_name(d):
    return "CSF (French-language schools)" if d["dn"] == 93 else d["name"]


def parse(s):
    """'2027-01-18' -> date; '2027-02' -> (2027, 2) month only; None -> None"""
    if not s:
        return None
    p = s.split("-")
    if len(p) == 3:
        return date(int(p[0]), int(p[1]), int(p[2]))
    return (int(p[0]), int(p[1]))


def long_date(s):
    v = parse(s)
    if v is None:
        return ""
    if isinstance(v, date):
        return f"{MONTHS[v.month - 1]} {v.day}, {v.year}"
    return f"{MONTHS[v[1] - 1]} {v[0]}"


def until(x):
    """Last day this step matters, as YYYY-MM-DD (end, else start; a month-only date counts to the month's end)."""
    s = x.get("end") or x.get("start")
    if not s:
        return ""
    if len(s) == 7:
        y, m = map(int, s.split("-"))
        return f"{y}-{m:02d}-28"
    return s


def span(x):
    a, b = x.get("start"), x.get("end")
    if a and b and a != b:
        pa, pb = parse(a), parse(b)
        if isinstance(pa, date) and isinstance(pb, date) and pa.year == pb.year:
            if pa.month == pb.month:
                return f"{MONTHS[pa.month - 1]} {pa.day} to {pb.day}, {pa.year}"
            return f"{MONTHS[pa.month - 1]} {pa.day} to {MONTHS[pb.month - 1]} {pb.day}, {pb.year}"
        return f"{long_date(a)} to {long_date(b)}"
    if a:
        return long_date(a)
    if b:
        return "by " + long_date(b)
    return "Date not given"


def tile(x, big=False):
    """Calendar tile: month on top, day large."""
    v = parse(x.get("start")) or parse(x.get("end"))
    if v is None:
        return '<span class="kg-tile kg-tile-tbd" aria-hidden="true"><span class="kg-m">Date</span><span class="kg-d">TBA</span></span>'
    if isinstance(v, date):
        m, d_ = MONTHS[v.month - 1][:3], str(v.day)
    else:
        m, d_ = str(v[0]), MONTHS[v[1] - 1][:3]
    return f'<span class="kg-tile{" kg-big" if big else ""}" aria-hidden="true"><span class="kg-m">{m}</span><span class="kg-d">{d_}</span></span>'


NOT_MAIN = re.compile(r"french|immersion|choice|lottery|cross|transfer|out[- ]of|catchment draw|result|information|info|session|night|evening|bus|decision|placement|waitlist|gradual|starts|notified|expression|nides|enviro|sibling|montessori|nature|late|open registration", re.I)


MAIN = {83: "Kindergarten and program of choice registration", 48: "Registration webform", 22: "Registration appointment request",
        61: "English Kindergarten registration", 42: "General registration", 70: "Registration opens", 75: "English kindergarten", 38: "Priority 1"}
INFO = re.compile(r"information|session|night|evening|bus|result|notified|decision|placement|waitlist|gradual|starts|assigned|deadline", re.I)


def main_step(d):
    """The one date parents most want: regular kindergarten registration for 2027-28, else another 2027-28 step, else last year's."""
    cur = [x for x in d["dates"] if x.get("school_year") == "2027-28"]
    old = [x for x in d["dates"] if x.get("school_year") != "2027-28"]
    if d["dn"] in MAIN:
        hit = [x for x in cur if x["label"].startswith(MAIN[d["dn"]])]
        if hit:
            return hit[0], True
        hit = [x for x in old if x["label"].startswith(MAIN[d["dn"]])]
        if hit:
            return hit[0], False
    reg = [x for x in cur if re.search(r"regist|kindergarten|application", x["label"], re.I) and not NOT_MAIN.search(x["label"])]
    if reg:
        return reg[0], True
    other = [x for x in cur if x.get("start") and not INFO.search(x["label"])]
    if other:
        return other[0], True
    oreg = [x for x in old if re.search(r"regist", x["label"], re.I) and x.get("start")]
    if oreg:
        return oreg[0], False
    if cur:
        return cur[0], True
    return (old[0], False) if old else (None, False)


def schools_of(SP, dn):
    return sorted([s for s in SP.SCHOOLS if s["t"] == "P" and s.get("dn") and int(s["dn"]) == dn], key=lambda s: s["n"])


def cities_of(SP, dn):
    cnt = {}
    for s in schools_of(SP, dn):
        if s["c"] in SP.CSLUG:
            cnt[s["c"]] = cnt.get(s["c"], 0) + 1
    return sorted(cnt, key=lambda c: -cnt[c])


def facts(items, cls="sp-facts"):
    lis = "".join(f'<li>{esc(i["text"])}{src(i.get("source"))}</li>' for i in items if i.get("text"))
    return f'<ul class="{cls}">{lis}</ul>' if lis else ""


def host(u):
    m = re.match(r"https?://([^/]+)", u or "")
    return m.group(1).replace("www.", "") if m else ""


def src(u):
    if not u:
        return ""
    return f' <a class="kg-src" href="{esc(u)}" rel="noopener" target="_blank">{esc(host(u))}</a>'


CSS = """<style>
.kg-hero{position:relative;border-radius:22px;overflow:hidden;margin:6px 0 10px;background:#2f3a30}
.kg-hero img{width:100%;height:340px;object-fit:cover;opacity:.78}
.kg-hero-txt{position:absolute;left:0;right:0;bottom:0;padding:26px 28px;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.72))}
.kg-hero-txt h1{font-size:2.2rem;color:#fff;margin:0 0 6px}
.kg-hero-txt p{margin:0;max-width:44rem}
.kg-kick{text-transform:uppercase;font-size:.8rem;letter-spacing:.06em;opacity:.9}
.kg-credit{font-size:.75rem;color:var(--muted);margin:0 0 18px}
.kg-lede{font-size:1.15rem}
.kg-row{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 14px;margin:0 0 10px}
.kg-card{flex:0 0 250px;scroll-snap-align:start;border:1.5px solid var(--mist);border-radius:18px;padding:14px;text-decoration:none;display:flex;gap:12px;align-items:flex-start;background:#fff}
.kg-card:hover{border-color:var(--slate)}
.kg-card strong{display:block;line-height:1.25}
.kg-card span.kg-l{display:block;font-size:.9rem;color:var(--muted);line-height:1.35;margin-top:4px}
.kg-tile{flex:0 0 auto;display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:58px;height:62px;border-radius:12px;background:var(--lime);border:1.5px solid var(--olive);line-height:1}
.kg-tile .kg-m{font-size:.75rem;text-transform:uppercase;letter-spacing:.05em;color:var(--olive-dark)}
.kg-tile .kg-d{font-size:1.45rem;font-weight:600;color:var(--ink);margin-top:3px}
.kg-tile.kg-big{width:76px;height:82px}
.kg-tile.kg-big .kg-d{font-size:2rem}
.kg-tile-tbd{background:#f2f2f2;border-color:var(--mist)}
.kg-tile-tbd .kg-d{font-size:1rem}
.kg-now{display:none;font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em;background:var(--slate);color:#fff;border-radius:999px;padding:2px 8px;margin-top:6px}
.is-now .kg-now{display:inline-block}
.kg-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:12px 0 26px;padding:0;list-style:none}
.kg-grid li{margin:0}
.kg-grid .kg-card{height:100%}
.kg-badge{display:inline-block;white-space:nowrap;font-size:.72rem;font-weight:600;border-radius:999px;padding:2px 9px;margin-top:6px}
.kg-badge.ok{background:#e3efd6;color:#3d5a1e}
.kg-badge.part{background:#eef5c2;color:#55552F}
.kg-badge.wait{background:#eceff2;color:#4c6474}
.kg-find{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0 6px}
.kg-find input{flex:1 1 260px;font:inherit;padding:12px 16px;border:1.5px solid var(--mist);border-radius:999px}
.kg-region{margin-top:26px}
.kg-timeline{list-style:none;padding:0;margin:14px 0 22px}
.kg-timeline li{display:flex;gap:14px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #e6e9ec}
.kg-timeline li.kg-past{opacity:.55}
.kg-timeline strong{display:block;line-height:1.3}
.kg-when{display:block;font-size:.95rem}
.kg-old{display:inline-block;font-size:.72rem;font-weight:600;text-transform:uppercase;background:#fbe9d6;color:#7a4a12;border-radius:999px;padding:2px 8px;margin-left:6px}
.kg-status{border-radius:16px;padding:14px 18px;margin:14px 0 18px;background:var(--lime)}
.kg-status.wait{background:#eef1f4}
.kg-status p{margin:0}
.kg-src{font-size:.8rem;color:var(--slate-dark);white-space:nowrap}
.kg-steps{counter-reset:k;list-style:none;padding:0;margin:12px 0 22px}
.kg-steps li{counter-increment:k;position:relative;padding:0 0 14px 46px}
.kg-steps li:before{content:counter(k);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:var(--slate);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600}
.kg-btns{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0 20px}
.kg-btn2{display:inline-block;border:1.5px solid var(--slate);color:var(--slate-dark);text-decoration:none;border-radius:999px;padding:12px 22px;font-size:.95rem}
.kg-schools{columns:2 230px;padding-left:18px;margin:10px 0 20px}
.kg-schools li{break-inside:avoid;font-size:.95rem}
.kg-stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:12px 0 14px}.kg-stat{background:var(--lime);border-radius:16px;padding:12px 14px}.kg-stat strong{display:block;font-size:1.8rem;line-height:1.1}.kg-stat span{font-size:.9rem;color:var(--muted)}
.kg-faq details{border-bottom:1px solid #e6e9ec;padding:10px 0}
.kg-faq summary{cursor:pointer;font-weight:500}
@media (max-width:700px){.kg-hero img{height:250px}.kg-hero-txt{padding:18px}.kg-hero-txt h1{font-size:1.55rem}.kg-card{flex-basis:220px}}
</style>"""

JS = """<script>
(function(){var t=new Date(),p=function(n){return(n<10?'0':'')+n},d=t.getFullYear()+'-'+p(t.getMonth()+1)+'-'+p(t.getDate());
document.querySelectorAll('[data-until]').forEach(function(e){var u=e.getAttribute('data-until');if(u&&u<d){if(e.hasAttribute('data-hide'))e.hidden=true;else e.classList.add('kg-past');}});
document.querySelectorAll('[data-start]').forEach(function(e){var s=e.getAttribute('data-start'),u=e.getAttribute('data-until')||s;if(s&&s.length==10&&s<=d&&d<=u){e.classList.add('is-now');var n=e.querySelector('.kg-now');if(n)n.textContent='Open now';}});
var q=document.getElementById('kg-q');if(q)q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();
document.querySelectorAll('[data-k]').forEach(function(e){e.hidden=v&&e.getAttribute('data-k').indexOf(v)<0;});
document.querySelectorAll('.kg-region').forEach(function(r){r.hidden=v&&!r.querySelector('[data-k]:not([hidden])');});});})();
</script>"""


def remind(SP, place):
    return SP.remind_html(place)


def photo_block(i, h1, kicker, sub):
    u, alt, credit = PHOTOS[i % len(PHOTOS)]
    return (f'<div class="kg-hero"><img src="{esc(u)}" alt="{esc(alt)}" width="1200" height="400" fetchpriority="high">'
            f'<div class="kg-hero-txt"><p class="kg-kick">{esc(kicker)}</p><h1>{esc(h1)}</h1><p>{esc(sub)}</p></div></div>'
            f'<p class="kg-credit">{esc(credit)}</p>')


def card(d, SP):
    x, cur = main_step(d)
    lab, cls = STATUS[d["status"]]
    k = (d["name"] + " sd" + str(d["dn"]) + " " + " ".join(cities_of(SP, d["dn"]))).lower()
    if d["dn"] == 93:
        k += " csf francophone french"
    if x:
        when = span(x) if cur else f"Last year: {span(x)}"
        what = esc(x["label"])
    else:
        when, what = "Check the district's page", "No dates posted yet"
    return (f'<li data-k="{esc(k)}"><a class="kg-card" href="{url_of(d)}">{tile(x) if x and cur else tile({})}'
            f'<span><strong>{esc(short_name(d))}</strong><span class="kg-l">{what}: {esc(when)}</span>'
            f'<span class="kg-badge {cls}">{lab}</span></span></a></li>')


def upcoming(SP, today):
    rows = []
    for d in DATA:
        for x in d["dates"]:
            if x.get("school_year") != "2027-28" or not x.get("start") or len(x["start"]) != 10:
                continue
            if until(x) < today:
                continue
            rows.append((x["start"], d, x))
    rows.sort(key=lambda r: (r[0], r[1]["name"]))
    out, per = [], {}
    for r in rows:
        if SKIP_SOON.search(r[2]["label"]) or per.get(r[1]["dn"], 0) >= 2:
            continue
        per[r[1]["dn"]] = per.get(r[1]["dn"], 0) + 1
        out.append(r)
    return out


SKIP_SOON = re.compile(r"information|session|night|evening|bus|result|notified|decision|placement|gradual|starts|waitlist|assigned|party|event|deadline \(current|late registration|open registration|sibling|pathways|enviro", re.I)


def hub_page(SP):
    today = date.today().isoformat()
    cr_html, cr_ld = SP.crumbs([("School rankings", "/schools/"), ("Kindergarten registration", "")])
    up = upcoming(SP, today)[:14]
    row = "".join(f'<a class="kg-card" href="{url_of(d)}" data-hide data-until="{until(x)}" data-start="{x["start"]}">{tile(x)}'
                  f'<span><strong>{esc(short_name(d))}</strong><span class="kg-l">{esc(x["label"])}: {esc(span(x))}</span><span class="kg-now"></span></span></a>'
                  for _, d, x in up)
    regions = ""
    for name, dns in REGIONS:
        items = "".join(card(BY[n], SP) for n in dns if n in BY)
        regions += f'<div class="kg-region"><h2>{esc(name)}</h2><ul class="kg-grid">{items}</ul></div>'
    n_posted = sum(1 for d in DATA if d["status"] == "posted")
    faq = hub_faq()
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faq)
    body = f"""{CSS}<section class="sp-sec"><div class="wrap sp">
{cr_html}
{photo_block(0, "Kindergarten registration in B.C. for September 2027", "Every B.C. school district, checked December 22, 2026", "If your child was born in 2022, they can start kindergarten in September 2027. Here is when and how to register in every district.")}
<p class="kg-lede">Every school district in B.C. sets its own kindergarten dates. We read all {len(DATA)} district websites and put the dates in one place: {n_posted} districts have posted their 2027-28 dates so far, and we will add the rest as they post them in January.</p>
<p class="sp-sub">Each date links to the district page it came from. Districts sometimes change dates, so check with your district before you apply.</p>

<h2 id="soon">Coming up next</h2>
<div class="kg-row">{row}</div>

<h2 id="find">Find your district</h2>
<div class="kg-find"><input id="kg-q" type="search" placeholder="Type your city or district, like Surrey or Kelowna" aria-label="Find your school district"></div>
<p class="sp-sub">Not sure which district you are in? Type your address into our <a href="/schools/">school finder</a> and it shows your district and catchment school.</p>
{regions}

<h2 id="how">How kindergarten registration works in B.C.</h2>
<ol class="kg-steps">
<li><strong>Check your child's age.</strong> Children start kindergarten in September of the year they turn five, so children born in 2022 start in September 2027 (<a href="{GOV_K}" rel="noopener" target="_blank">Province of B.C.</a>).</li>
<li><strong>Find your catchment school.</strong> Most districts place children at the public school for their home address first. Use your district's school locator, linked on each district page, or our <a href="/schools/">school finder</a>.</li>
<li><strong>Look for program dates first.</strong> French immersion, Montessori and other programs of choice often take applications before regular registration, and many use a lottery. <a href="/schools/guides/french-immersion-bc/">French immersion in B.C.</a></li>
<li><strong>Get your documents ready.</strong> Districts ask for proof of your child's age, proof of your address and proof of guardianship, plus citizenship or residency papers. Each district page lists what that district asks for.</li>
<li><strong>Register in the window.</strong> Some districts treat everyone in the window the same; others go by the time you apply. Each district page says which.</li>
</ol>

<h2 id="faq">Questions parents ask</h2>
<div class="kg-faq">{faq_html}</div>

{remind(SP, "your district")}
<h2>More for school-age families</h2>
<ul class="sp-facts"><li><a href="/schools/">Search and compare every B.C. elementary school</a></li>
<li><a href="/schools/guides/catchment-and-cross-boundary/">How catchments and cross-boundary requests work</a></li>
<li><a href="/schools/guides/how-to-tour-a-school/">School tour checklist</a></li>
<li><a href="/recipes/lunchbox/">Lunchbox recipes for kindergarten</a></li></ul>
<p class="sp-sub">Last checked December 22, 2026. Dates come from each school district's own website and the Province of B.C.</p>
</div></section>
{JS}"""
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": "Kindergarten registration in B.C. for September 2027: every school district",
           "description": hub_desc(), "datePublished": PUBLISHED, "dateModified": max(d["checked"] for d in DATA), "image": PHOTOS[0][0],
           "author": {"@type": "Organization", "name": "Nurtured by Aanchal", "url": "https://nurturedbyaanchal.com/about/"},
           "publisher": {"@type": "Organization", "name": "Nurtured by Aanchal", "logo": {"@type": "ImageObject", "url": "https://nurturedbyaanchal.com/favicon.png"}},
           "mainEntityOfPage": "https://nurturedbyaanchal.com" + BASE},
          {"@context": "https://schema.org", "@type": "ItemList", "name": "Kindergarten registration by B.C. school district",
           "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + url_of(d), "name": f"{d['name']} (SD{d['dn']})"} for i, d in enumerate(sorted([d for d in DATA if not is_thin(d)], key=lambda d: d['dn']), 1)]},
          faq_ld(faq)]
    x = cr_ld + "".join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in ld) + og(PHOTOS[0])
    return "Kindergarten registration B.C. 2027: dates by district", hub_desc(), x, body


def hub_desc():
    return "Kindergarten registration dates for September 2027 in every B.C. school district: when it opens, French immersion lotteries, what to bring and how to register."


def og(p):
    return f'<meta property="og:image" content="{esc(p[0])}">\n'


def hub_faq():
    van, sur, coq = BY.get(39), BY.get(36), BY.get(43)
    def m(d):
        x, cur = main_step(d)
        return f'{esc(x["label"])}: {esc(span(x))}' if x and cur else "not posted yet"
    return [
        ("Who can start kindergarten in B.C. in September 2027?",
         f'Children born in 2022. In B.C., children start kindergarten in September of the year they turn five, and must be registered for school or homeschooling by the year they turn six (<a href="{GOV_K}" rel="noopener" target="_blank">Province of B.C.</a>).'),
        ("When does kindergarten registration open in B.C. for 2027?",
         "Each district sets its own dates. A few opened in the fall of 2026, such as Richmond, North Vancouver and West Vancouver, and most open in January or February 2027. "
         f'Vancouver: {m(van)}. Surrey: {m(sur)}. Coquitlam: {m(coq)}. The full list is on this page.'),
        ("Is kindergarten registration first come, first served?",
         "It depends on the district. Some, like Burnaby and Richmond, give everyone who registers in the priority window the same chance. Others, like West Vancouver and Maple Ridge-Pitt Meadows, go by when you applied within each priority group. Each district page says how that district does it."),
        ("How does the French immersion lottery work?",
         "Most districts take French immersion applications in a short window, often before regular kindergarten registration, and hold a random draw when there are more children than seats. Siblings of current students usually get priority. Each district page has its own dates."),
        ("What documents do I need to register for kindergarten?",
         "Most districts ask for your child's birth certificate or passport, proof of your home address (often two documents), your own photo ID, and proof of citizenship or immigration status. The exact list is on each district page."),
        ("What if my district hasn't posted its dates yet?",
         "Many smaller districts post their dates in January. We check every district again then and update its page. You can also email us for a reminder."),
    ]


def faq_ld(faq):
    strip = lambda a: re.sub(r"<[^>]+>", "", a)
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(strip(a))}} for q, a in faq]}


def glance(SP, d):
    """District-specific numbers from our own schools data."""
    sch = schools_of(SP, d["dn"])
    if not sch:
        return ""
    fi = [x for x in sch if x.get("fi")]
    cities = cities_of(SP, d["dn"])
    allc = sorted({x["c"] for x in sch})
    full = [x for x in sch if x.get("full")]
    cells = [(str(len(sch)), "public elementary schools in our rankings"),
             (str(len(fi)), ("of them offers French immersion" if len(fi) == 1 else "of them offer French immersion") if fi else "offer French immersion in our data"),
             (str(len(allc)), "communities served" if len(allc) != 1 else "community served")]
    tiles = "".join(f'<div class="kg-stat"><strong>{a}</strong><span>{esc(b)}</span></div>' for a, b in cells)
    lines = []
    if fi:
        lines.append("French immersion schools: " + ", ".join(f'<a href="{SP.surl(x)}">{esc(x["n"])}</a>' for x in fi[:8]) + (f" and {len(fi) - 8} more" if len(fi) > 8 else "") + ".")
    lines.append("Communities: " + ", ".join((f'<a href="/schools/{SP.CSLUG[c]}/">{esc(c)}</a>' if c in SP.CSLUG else esc(c)) for c in allc[:14]) + (f" and {len(allc) - 14} more" if len(allc) > 14 else "") + ".")
    if full:
        lines.append(f"{len(full)} of these schools were full for 2026-27 kindergarten, so in-catchment families may face a draw: " + ", ".join(f'<a href="{SP.surl(x)}">{esc(x["n"])}</a>' for x in full[:6]) + ".")
    return (f'<h2 id="glance">{esc(d["name"])} schools at a glance</h2><div class="kg-stats">{tiles}</div>'
            + "".join(f"<p>{l}</p>" for l in lines)
            + '<p class="sp-sub">From the B.C. Ministry of Education school list and test results we use for our rankings.</p>')


def district_page(SP, d, region_i):
    nm = d["name"]
    title_nm = short_name(d)
    cr_html, cr_ld = SP.crumbs([("School rankings", "/schools/"), ("Kindergarten registration", BASE), (f"{title_nm} (SD{d['dn']})", "")])
    x, cur = main_step(d)
    lab, cls = STATUS[d["status"]]
    checked = long_date(d["checked"])
    # status box
    if d["status"] == "posted" and x:
        status = f'<div class="kg-status"><p><strong>{esc(x["label"])}: {esc(span(x))}.</strong> {esc(x["text"])}{src(x.get("source"))}</p></div>'
    elif d["status"] == "partial":
        status = (f'<div class="kg-status"><p><strong>{esc(nm)} has posted some 2027-28 dates, but not every kindergarten date yet</strong> (checked {checked}). '
                  'The dates it has posted are below. We will check again in January.</p></div>')
    elif d["status"] == "last_year":
        status = (f'<div class="kg-status wait"><p><strong>{esc(nm)} hasn\'t posted its 2027-28 kindergarten dates yet</strong> (checked {checked}). '
                  'Last year\'s dates are below, clearly marked, so you know roughly when to expect them. We will check again in January.</p></div>')
    elif d["dn"] == 93:
        status = ('<div class="kg-status"><p><strong>The CSF takes kindergarten registrations all year</strong>, online through MyEducation BC, and doesn\'t set a registration week. '
                  f'It asks families to register early (checked {checked}).{src(d["how"][1]["source"] if len(d.get("how") or []) > 1 else d.get("reg_url"))}</p></div>')
    else:
        status = (f'<div class="kg-status wait"><p><strong>We couldn\'t find 2027-28 kindergarten dates on {esc(nm)}\'s website</strong> (checked {checked}). '
                  'Contact the district or your local school, and check back here in January.</p></div>')
    # timeline
    tl = ""
    for st in d["dates"]:
        old = st.get("school_year") != "2027-28"
        tl += (f'<li data-until="{until(st)}" data-start="{st.get("start") or ""}">{tile(st)}<span><strong>{esc(st["label"])}'
               + ('<span class="kg-old">Last year</span>' if old else '') + f'</strong><span class="kg-when">{esc(span(st))}'
               + (f', {esc(st["time"])}' if st.get("time") and st["time"] not in span(st) else "") + '</span>'
               f'<span class="kg-l">{esc(st["text"])}{src(st.get("source"))}</span><span class="kg-now"></span></span></li>')
    timeline = f'<h2 id="dates">Key dates</h2><ul class="kg-timeline">{tl}</ul>' if tl else ""
    secs = ""
    for hid, h, k in [("who", "Who can register", "eligibility"), ("how", "How to register", "how"), ("bring", "What to bring", "documents"),
                      ("catchment", "Catchment and out-of-catchment", "catchment"),
                      ("french", "French immersion and programs of choice", "french"), ("more", "Good to know", "notes")]:
        f = facts(d.get(k) or [])
        if k == "catchment" and d.get("catchment_tool"):
            f += f'<p><a class="kg-btn2" href="{esc(d["catchment_tool"])}" rel="noopener" target="_blank">Find your catchment school ({esc(host(d["catchment_tool"]))})</a></p>'
        if f:
            secs += f'<h2 id="{hid}">{esc(h)}</h2>{f}'
    btns = ""
    if d.get("reg_url"):
        btns += f'<a class="btn" href="{esc(d["reg_url"])}" rel="noopener" target="_blank">{esc(nm)} registration page</a>'
    if d.get("home_url"):
        btns += f'<a class="kg-btn2" href="{esc(d["home_url"])}" rel="noopener" target="_blank">District website</a>'
    # schools in our data
    sch = schools_of(SP, d["dn"])
    fi = [s for s in sch if s.get("fi")]
    cities = cities_of(SP, d["dn"])
    city_l = " · ".join(f'<a href="/schools/{SP.CSLUG[c]}/">{esc(c)} schools</a>' for c in cities[:8])
    sch_html = ""
    if sch:
        sch_html = (f'<h2 id="schools">Public elementary schools in {esc(nm)}</h2>'
                    f'<p>Compare test results, see each school\'s catchment notes and read what parents should know before you register.' + (f' {city_l}' if city_l else '') + '</p>'
                    f'<ul class="kg-schools">' + "".join(f'<li><a href="{SP.surl(s)}">{esc(s["n"])}</a>{" (French immersion)" if s.get("fi") else ""}</li>' for s in sch) + '</ul>')
    faq = district_faq(d)
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faq)
    srcs = []
    for k in ("dates", "eligibility", "how", "documents", "catchment", "french", "notes"):
        for it in d.get(k) or []:
            u = it.get("source")
            if u and u not in srcs:
                srcs.append(u)
    src_html = "".join(f'<li><a href="{esc(u)}" rel="noopener" target="_blank">{esc(u)}</a></li>' for u in srcs)
    near = [BY[n] for n in next((dns for _, dns in REGIONS if d["dn"] in dns), []) if n != d["dn"] and n in BY]
    near_html = " · ".join(f'<a href="{url_of(o)}">{esc(short_name(o))}</a>' for o in near)
    h1 = f"{title_nm} kindergarten registration for September 2027" if d["dn"] != 93 else "CSF (French-language schools) kindergarten registration for September 2027"
    sub = f"School District {d['dn']}: dates, how to register, what to bring and French immersion. Checked {checked}."
    body = f"""{CSS}<section class="sp-sec"><div class="wrap sp">
{cr_html}
{photo_block(region_i, h1, lab, sub)}
{status}
<div class="kg-btns">{btns}</div>
{timeline}
{secs}
{glance(SP, d)}
{sch_html}
<h2 id="faq">Questions parents ask</h2>
<div class="kg-faq">{faq_html}</div>
{remind(SP, nm)}
{f'<h2>Nearby districts</h2><p>{near_html}</p>' if near_html else ''}
<p><a href="{BASE}">Kindergarten registration in every B.C. district</a></p>
<h2>Sources</h2><p class="sp-sub">Read on the school district's own website{" and the Province of B.C." if any("gov.bc.ca" in u for u in srcs) else ""}, checked {checked}. Districts sometimes change dates, so confirm with the district before you apply.</p>
<ul class="sources">{src_html}</ul>
</div></section>
{JS}"""
    desc = district_desc(d)
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "datePublished": PUBLISHED, "dateModified": d["checked"],
           "image": PHOTOS[region_i % len(PHOTOS)][0],
           "author": {"@type": "Organization", "name": "Nurtured by Aanchal", "url": "https://nurturedbyaanchal.com/about/"},
           "publisher": {"@type": "Organization", "name": "Nurtured by Aanchal", "logo": {"@type": "ImageObject", "url": "https://nurturedbyaanchal.com/favicon.png"}},
           "mainEntityOfPage": "https://nurturedbyaanchal.com" + url_of(d)}, faq_ld(faq)]
    xh = cr_ld + "".join(f'<script type="application/ld+json">{json.dumps(o)}</script>\n' for o in ld) + og(PHOTOS[region_i % len(PHOTOS)])
    title = f"{title_nm} kindergarten registration 2027 (SD{d['dn']})"
    return title, desc, xh, body


def district_desc(d):
    x, cur = main_step(d)
    nm = short_name(d)
    if x and cur:
        return f"{nm} (SD{d['dn']}) kindergarten registration for September 2027: {x['label'].lower()} {span(x)}. Who can register, what to bring, catchment and French immersion dates."
    return f"{nm} (SD{d['dn']}) kindergarten registration for September 2027: what is posted so far, last year's dates, who can register, what to bring and catchment rules."


def district_faq(d):
    nm = short_name(d)
    x, cur = main_step(d)
    if x and cur:
        a1 = f'{esc(x["text"])} (from the district\'s website, checked {long_date(d["checked"])}).'
    elif x:
        a1 = f'{esc(nm)} hasn\'t posted its 2027-28 dates yet (checked {long_date(d["checked"])}). Last year: {esc(x["label"].lower())}, {esc(span(x))}.'
    else:
        a1 = f'{esc(nm)} hasn\'t posted its 2027-28 dates on its website yet (checked {long_date(d["checked"])}). Contact the district or your local school.'
    out = [(f"When is kindergarten registration in {nm} for 2027?", a1)]
    if d.get("eligibility"):
        out.append((f"Who can register for kindergarten in {nm} for September 2027?", esc(d["eligibility"][0]["text"])))
    else:
        out.append((f"Who can register for kindergarten in {nm} for September 2027?",
                    f'Children born in 2022. In B.C., children start kindergarten in September of the year they turn five (<a href="{GOV_K}" rel="noopener" target="_blank">Province of B.C.</a>).'))
    if d.get("documents"):
        out.append((f"What documents do I need to register for kindergarten in {nm}?", " ".join(esc(i["text"]) for i in d["documents"][:3])))
    if d.get("french"):
        out.append((f"When is the French immersion kindergarten application in {nm}?", " ".join(esc(i["text"]) for i in d["french"][:2])))
    return out


def build(SP, write, head, header, footer, tail):
    """Writes the hub and the district pages. Returns their paths (for the sitemap)."""
    paths = []
    t, dsc, x, b = hub_page(SP)
    write(BASE, head(t, dsc, BASE, x) + header("/schools/") + b + tail + footer())
    paths.append(BASE)
    SP.SCHOOL_MOD[BASE] = max(d["checked"] for d in DATA)
    for ri, (_, dns) in enumerate(REGIONS):
        for n in dns:
            d = BY.get(n)
            if not d:
                continue
            p = url_of(d)
            t, dsc, x, b = district_page(SP, d, ri)
            h = head(t, dsc, p, x)
            if is_thin(d):     # not enough district facts yet: keep it for visitors, out of search until refreshed
                h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, follow">', h)
                write(p, h + header("/schools/") + b + tail + footer())
                continue
            write(p, h + header("/schools/") + b + tail + footer())
            paths.append(p)
            SP.SCHOOL_MOD[p] = d["checked"]
    return paths


def district_link(dn):
    """For school pages: (url, name) of the district's kindergarten page, or None."""
    d = BY.get(int(dn)) if dn else None
    return (url_of(d), d["name"]) if d else None
