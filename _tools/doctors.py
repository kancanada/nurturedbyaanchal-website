"""B.C. doctor and walk-in clinic finder: /doctors/ hub, city pages and /doctors/emergency-departments/.
Data: data/doctors.json, made by _tools/doctors_refresh.py from HealthLink BC's open data (weekly workflow
.github/workflows/doctors-refresh.yml). Added by Claude on Dec 22, 2026 at Anuj's request (see CLAUDE-CHANGES.md).

Rules for this section (health information has to be right):
- Never say or suggest that a doctor or clinic is accepting new patients. No official source that allows reuse
  publishes that, so the pages send families to the Health Connect Registry (the province's waitlist) instead.
- No wait times, ratings or reviews. Hours are HealthLink BC's listed usual hours; always say to call first.
- Every page carries the 9-1-1 / 8-1-1 box.
- Urgent and Primary Care Centres are linked, not listed: HealthLink BC's UPCC file is "Access Only" (no reuse)."""
import html, json, math, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://nurturedbyaanchal.com"
_P = os.path.join(ROOT, "data", "doctors.json")
DATA = json.load(open(_P, encoding="utf-8")) if os.path.exists(_P) else None
esc = lambda t: html.escape(str(t or ""))

CITY_MIN = 3   # a city gets its own page at 3+ clinics
HERO = ("https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Doctor_uses_a_stethoscope_to_examine_a_young_patient.JPEG/1280px-Doctor_uses_a_stethoscope_to_examine_a_young_patient.JPEG",   # a standard thumb size (other widths get refused)
        "A smiling toddler on an exam table while a doctor listens to her chest with a stethoscope",
        "Photo: U.S. DoD, public domain")
HCR_REG = "https://hcr.healthlinkbc.ca/"
HCR_INFO = "https://www.healthlinkbc.ca/find-care/health-connect-registry"
UPCC_URL = "https://www.healthlinkbc.ca/health-services/urgent-and-primary-care-centres"
DIRECTORY_URL = "https://www.healthlinkbc.ca/find-care/find-health-services"
PHARM_URL = "https://www2.gov.bc.ca/minorailments"
PATHWAYS_URL = "https://pathwaysmedicalcare.ca"
CPSBC_NOTE = "https://divisionsbc.ca/provincial/news-and-events/news-and-notes/changes-cpsbc-physician-directory"
OGL = "https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc"
METRO = ["Vancouver", "Burnaby", "Surrey", "Richmond", "Coquitlam", "North Vancouver", "West Vancouver", "New Westminster", "Delta",
         "Langley", "Maple Ridge", "Port Coquitlam", "Port Moody", "Pitt Meadows", "White Rock"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DAY_LONG = dict(zip(DAYS, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]))
MODE = {"walk": ("Walk in", "No appointment needed, but you may wait"), "appt": ("Book a same-day visit", "Call or book online first; no walk-ins"),
        "phone": ("Phone or video only", "No in-person visits"), "varies": ("Call to check", "How you're seen varies by location")}


def slug(t):
    t = t.lower().replace("’", "").replace("'", "").replace(".", "")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


CLINICS = DATA["clinics"] if DATA else []
ERS = DATA["ers"] if DATA else []
META = DATA["meta"] if DATA else {}
BYCITY = {}
for _c in CLINICS:
    BYCITY.setdefault(_c["c"], []).append(_c)
_ER_CITIES = {e["c"] for e in ERS}
# Dec 22, 2026 (Anuj: "make sure not to leave it thin"): a city page needs 4+ clinics, or 3+ and its own emergency department.
CITIES = sorted([c for c, l in BYCITY.items() if len(l) >= 4 or (len(l) >= CITY_MIN and c in _ER_CITIES)], key=lambda c: (-len(BYCITY[c]), c))
CSLUG = {c: slug(c) for c in CITIES}
PATHS, MOD = [], {}


def city_page_slug(city):
    """For other sections (child care, schools): the /doctors/ city page for a city, or "" if it has none."""
    return CSLUG.get(city, "")


def _d(iso):
    from datetime import date
    y, m, d = map(int, iso.split("-"))
    return date(y, m, d).strftime("%B %-d, %Y")


CHECKED = _d(META["checked"]) if META else ""


def t12(hhmm):
    h, m = map(int, hhmm.split(":"))
    if h == 24 or (h == 0 and m == 0):
        return "midnight"
    s = "AM" if h < 12 else "PM"
    h = h % 12 or 12
    return f"{h}:{m:02d} {s}" if m else f"{h} {s}"


def week_rows(h):
    out = []
    for d in DAYS:
        r = h.get(d)
        out.append((DAY_LONG[d], ", ".join(f"{t12(a)} to {t12(b)}" for a, b in r) if r else "Closed"))
    return out


def weekend(c):
    return bool(c["h"].get("Sat") or c["h"].get("Sun"))


def evening(c):
    return any(b >= "18:00" or b <= a for r in c["h"].values() for a, b in r)


def km(a, b):
    r = math.pi / 180
    dl, dn = (b["lat"] - a["lat"]) * r, (b["lng"] - a["lng"]) * r
    x = math.sin(dl / 2) ** 2 + math.cos(a["lat"] * r) * math.cos(b["lat"] * r) * math.sin(dn / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(x))


def er_label(e):
    if e["n"]:
        return e["n"] if e["c"].lower() in e["n"].lower() or "Children" in e["n"] else f'{e["n"]}, {e["c"]}'
    return f'{e["c"]} emergency (health centre)'


def tel(p):
    return re.sub(r"[^0-9+]", "", p or "")


def _mt(*p):
    import hashlib
    try:
        return hashlib.md5(open(os.path.join(ROOT, *p), "rb").read()).hexdigest()[:8]
    except OSError:
        return "0"


CSS_LINK = lambda: (f'<link rel="stylesheet" href="/assets/childcare.css?v={_mt("assets", "childcare.css")}">\n'
                    f'<link rel="stylesheet" href="/assets/doctors.css?v={_mt("assets", "doctors.css")}">\n')


# ---------- the finder data the page loads ----------
def finder_json():
    rows = [[c["id"], c["n"], c["c"], c["a"], c["p"], c["lat"], c["lng"], c["ph"], c["w"], c["m"], c["v"], c["y"], c["how"],
             c["h"], c["hn"], c["wc"], c["l"]] for c in CLINICS]
    ers = [[er_label(e), e["c"], e["a"], e["lat"], e["lng"], e["ph"], e["w"], e["h24"], e["h"], e["hn"], e["k"], e["org"]] for e in ERS]
    json.dump({"m": {"checked": META["checked"], "n": len(rows)}, "c": rows, "e": ers},
              open(os.path.join(ROOT, "data", "doctors-finder.json"), "w"), separators=(",", ":"), ensure_ascii=False)


def langs_all():
    from collections import Counter
    n = Counter(l for c in CLINICS for l in c["l"])
    return [l for l, k in n.most_common() if k >= 2]


def tool_html(city=""):
    m = "".join(f'<option value="{esc(c)}"{" selected" if c == city else ""}>{esc(c)}</option>' for c in METRO if c in BYCITY)
    rest = "".join(f'<option value="{esc(c)}"{" selected" if c == city else ""}>{esc(c)}</option>' for c in sorted(BYCITY) if c not in METRO)
    lang = "".join(f'<option value="{esc(l)}">{esc(l)}</option>' for l in langs_all())
    chips = [("walk", "Walk in, no appointment"), ("appt", "Book same day"), ("virt", "Phone or video visits"), ("open", "Open now"),
             ("wknd", "Open weekends"), ("eve", "Open evenings"), ("wc", "Wheelchair access")]
    ch = "".join(f'<button type="button" class="sr-chip" data-f="{k}" aria-pressed="false">{v}</button>' for k, v in chips)
    return f"""<section class="cc-tool dr-tool" id="tool" aria-label="Find a walk-in clinic near you" data-city="{esc(city)}">
  <form class="sr-addr" id="drAForm" role="search"><label for="drA" class="sr-lab">Your address or neighbourhood</label>
    <div class="sr-addr-row"><input id="drA" type="search" placeholder="e.g. 2550 W 10th Ave, Vancouver" autocomplete="street-address" enterkeyhint="search"><button type="submit" class="btn">Find clinics</button></div></form>
  <p class="sr-amsg" id="drAMsg" aria-live="polite" hidden></p>
  <p class="sr-alinks"><button type="button" class="sr-link" id="drNear">Use my location</button><a href="#drFilters">Search by name or city</a></p>
  <div class="cc-filters" id="drFilters">
    <div class="sr-row">
      <label><span class="sr-vh">City</span><select id="drCity"><option value="">All of B.C.</option><optgroup label="Metro Vancouver">{m}</optgroup><optgroup label="All cities A to Z">{rest}</optgroup></select></label>
      <label class="cc-q"><span class="sr-vh">Clinic name</span><input id="drQ" type="search" placeholder="Clinic name" autocomplete="off" enterkeyhint="search"></label>
    </div>
    <div class="sr-chips" role="group" aria-label="Filters">{ch}</div>
    <div class="sr-row dr-row2"><label><span class="sr-vh">Language</span><select id="drLang"><option value="">Doctor speaks: any language</option>{lang}</select></label>
      <label class="dr-ertoggle"><input type="checkbox" id="drEr" checked> Show emergency departments on the map</label></div>
  </div>
  <div id="drMapWrap"><div id="drMap" class="sr-map cc-map"><button type="button" class="sr-mapload">Loading the map...</button></div>
  <p class="sr-legend" aria-label="Map key"><span><i class="dr-k-walk"></i>Walk in</span><span><i class="dr-k-appt"></i>Book first or call</span><span><i class="dr-k-er"></i>Emergency (hospital)</span><span><i class="me"></i>You</span></p></div>
  <p class="sr-count" id="drCount" aria-live="polite"><b>{len(CLINICS)}</b> walk-in clinics in B.C.</p>
  <ol class="cc-list" id="drList"></ol>
  <button type="button" class="btn sr-more" id="drMore" hidden>Show more</button>
  <div class="dr-ernear" id="drErNear" hidden></div>
  <p class="cc-agenote">Hours are the usual hours HealthLink BC lists. Clinics often stop taking patients early when they're full, so call before you go.</p>
  <noscript><p>Turn on JavaScript to search the map. Every clinic is listed further down this page.</p></noscript>
</section>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media='all'">
<script>window.DR_DATA="/data/doctors-finder.json?v={_mt('data', 'doctors-finder.json')}";</script>
<script src="/assets/map-base.js?v={_mt('assets', 'map-base.js')}" defer></script>
<script src="/assets/doctors.js?v={_mt('assets', 'doctors.js')}" defer></script>"""


def hero(h1, lead, crumb=""):
    return f"""<header class="cc-hero dr-hero"><img src="{HERO[0]}" alt="{esc(HERO[1])}" width="1280" height="1286" referrerpolicy="no-referrer">
  <div class="cc-hero-txt">{crumb}<h1>{h1}</h1><p>{lead}</p></div><p class="cc-credit">{HERO[2]}</p></header>"""


EMERGENCY = """<aside class="dr-sos" aria-label="Emergencies and nurse advice">
  <p><a class="dr-sos-911" href="tel:911"><b>9-1-1</b><span>Emergency? Call now, or go to the nearest emergency department.</span></a></p>
  <p><a class="dr-sos-811" href="tel:811"><b>8-1-1</b><span>Not sure? HealthLink BC: talk to a nurse, day or night. Deaf or hard of hearing: 7-1-1.</span></a></p>
</aside>"""


def hcr_card(city=""):
    where = f" in {esc(city)}" if city else ""
    return f"""<section class="dr-hcr" aria-labelledby="hcr-h">
  <h2 id="hcr-h">No family doctor? Join the Health Connect Registry</h2>
  <p>It's B.C.'s waitlist for a family doctor or nurse practitioner. When a provider{where} has room for new patients, the team in your community contacts you, according to HealthLink BC.</p>
  <ul class="dr-ticks">
    <li>Register online in about five minutes, or call 8-1-1 any time.</li>
    <li>Have your Personal Health Number ready (it's on your BC Services Card).</li>
    <li>You can add everyone in your household, kids included.</li>
  </ul>
  <p class="dr-hcr-btns"><a class="btn" href="{HCR_REG}" rel="noopener" target="_blank">Register now</a> <a href="{HCR_INFO}" rel="noopener" target="_blank">How the registry works</a></p>
</section>"""


ACCEPTING = f"""<section class="dr-truth" aria-labelledby="acc-h">
  <h2 id="acc-h">Which family doctors are accepting new patients?</h2>
  <p>There's no official public list in B.C. that we can show you. The College of Physicians and Surgeons of B.C. <a href="{CPSBC_NOTE}" rel="noopener" target="_blank">stopped showing "accepting new patients" in its directory in 2018</a>, and the province now matches patients through the Health Connect Registry instead. So we don't mark any doctor as accepting patients.</p>
  <p>What works: join the registry, ask clinics near you directly (some say on their own website when they're taking patients), and ask friends whose doctor they see. <a href="{PATHWAYS_URL}" rel="noopener" target="_blank">Pathways</a>, run by B.C. doctors, also has a "find care" search.</p>
</section>"""


def other_care():
    return f"""<h2 id="today">Other ways to get care today</h2>
<ul class="dr-ways">
  <li><a href="{UPCC_URL}" rel="noopener" target="_blank"><strong>Urgent and primary care centres</strong><span>Same-day care for things that need a doctor in 12 to 24 hours, like a sprain or a cut that needs stitches. Often open evenings and weekends. Find one on HealthLink BC.</span></a></li>
  <li><a href="{PHARM_URL}" rel="noopener" target="_blank"><strong>Your pharmacist</strong><span>Pharmacists in B.C. can assess and treat 21 minor ailments, like pink eye, impetigo, cold sores and simple bladder infections, and prescribe birth control. Ask the pharmacy whether they see children.</span></a></li>
  <li><a href="tel:811"><strong>8-1-1 nurse line</strong><span>Talk to a registered nurse at HealthLink BC, any time, about whether you need to see someone today.</span></a></li>
  <li><a href="/doctors/emergency-departments/"><strong>Emergency departments</strong><span>All {len(ERS)} in B.C., with their hours. Some small-town ones aren't open around the clock.</span></a></li>
</ul>"""


STEPS = [
    ("Join the Health Connect Registry", "Online or by calling 8-1-1. Add everyone in your home who needs a doctor."),
    ("Keep your details current", "Update your phone number and address so the team can reach you when a doctor has room."),
    ("Ask clinics near you", "Call family practices nearby and ask if they're taking new patients or keep a waitlist."),
    ("Use walk-ins while you wait", "Walk-in clinics, urgent and primary care centres and pharmacists can help in the meantime."),
    ("Bring your records", "Once you're matched, ask your walk-in clinic to send your records to your new doctor."),
]


def steps_html():
    return '<ol class="cc-steps">' + "".join(f"<li><strong>{esc(t)}</strong><span>{esc(d)}</span></li>" for t, d in STEPS) + "</ol>"


def about_data():
    return f"""<h2 id="about-data">About this data</h2>
<ul class="sp-facts">
<li><strong>What's here:</strong> walk-in clinics and emergency departments from HealthLink BC's open data (<a href="{META['walkin_url']}" rel="noopener" target="_blank">Walk-in Clinics in BC</a> and <a href="{META['er_url']}" rel="noopener" target="_blank">Emergency Rooms in BC</a>), checked {CHECKED}. Hospital names come from HealthLink BC's open <a href="{META.get('hosp_url') or META['er_url']}" rel="noopener" target="_blank">Hospitals in BC</a> file; a few emergency departments in small health centres have no name there, so they show as the town's "emergency (health centre)". HealthLink BC reviews each listing with the clinic at least every two years.</li>
<li><strong>What's not here:</strong> which doctors are accepting new patients, wait times, ratings and reviews. No official source we can reuse publishes them, so we don't guess.</li>
<li><strong>Not every clinic is listed:</strong> HealthLink BC's list has {len(CLINICS)} walk-in clinics. Urgent and primary care centres are on <a href="{UPCC_URL}" rel="noopener" target="_blank">HealthLink BC's own page</a>, because that file isn't licensed for reuse. Search the <a href="{DIRECTORY_URL}" rel="noopener" target="_blank">HealthLink BC directory</a> for more.</li>
<li><strong>Hours:</strong> the usual hours the clinic gave HealthLink BC. Clinics close early when they're full and change hours on holidays, so call first.</li>
<li><strong>Updates:</strong> we check HealthLink BC's files every week. Something wrong? <a href="/contact/">Tell us</a>.</li>
</ul>
<p><small>Contains information licensed under the <a href="{OGL}" rel="noopener" target="_blank">Open Government Licence – British Columbia</a>. This page is general information, not medical advice.</small></p>"""


def trust():
    return (f'<p class="hub-trust">From HealthLink BC\'s open data, checked {CHECKED} · Call the clinic before you go · '
            f'<a href="#about-data">About the data</a></p>')


def crumbs(items):
    h = " › ".join(f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in items)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": t, **({"item": SITE + u} if u else {})} for i, (t, u) in enumerate(items, 1)]}
    return f'<p class="sp-crumbs">{h}</p>', ld


def faq_html(items):
    return '<div class="faqs">' + "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in items]}


def lds(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>\n' for o in objs)


HUB_FAQ = [
    ("How do I find a family doctor in B.C.?",
     f"Register with the <a href='{HCR_INFO}' rel='noopener' target='_blank'>Health Connect Registry</a> online or by calling 8-1-1. When a family doctor or nurse practitioner in your community has room, the local team contacts you. You can register everyone in your household."),
    ("Is there a list of family doctors accepting new patients in B.C.?",
     f"Not an official public one. The College of Physicians and Surgeons of B.C. stopped showing whether doctors accept new patients in 2018, and the province now matches people through the Health Connect Registry. Some clinics say on their own websites when they're taking patients, so it's worth calling clinics near you too."),
    ("What's the difference between a walk-in clinic and an urgent and primary care centre?",
     f"Walk-in clinics are doctors' offices that see people without a family doctor, or when their own doctor isn't available, for minor illness and injury. <a href='{UPCC_URL}' rel='noopener' target='_blank'>Urgent and primary care centres</a> are public centres for care you need within 12 to 24 hours, like a sprain or a cut that needs stitches, and they're often open evenings and weekends."),
    ("Do I need an appointment at a walk-in clinic?",
     "It depends on the clinic. Some take walk-ins, many now ask you to call or book online for a same-day visit, and some only do phone or video visits. Each listing here says which, and the filters let you pick."),
    ("Can a pharmacist help instead?",
     f"Often, yes. <a href='{PHARM_URL}' rel='noopener' target='_blank'>Pharmacists in B.C.</a> can assess and treat 21 minor ailments, including pink eye, impetigo, cold sores, diaper rash and simple urinary tract infections, and prescribe birth control. Ask the pharmacy whether they can see your child."),
    ("When should we go to emergency instead?",
     "Call 9-1-1 or go to the nearest emergency department for anything life-threatening, like trouble breathing, chest pain, a seizure, a serious injury or signs of a stroke. If you're not sure, call 8-1-1 to talk to a nurse."),
]


def clinic_li(c, show_city=False):
    lab, _ = MODE[c["m"]]
    tags = [f'<span class="cc-b dr-b-{c["m"]}">{lab}</span>']
    if c["v"] and c["m"] != "phone": tags.append('<span class="cc-b">Phone or video too</span>')
    if c["y"]: tags.append('<span class="cc-b">Youth</span>')
    if weekend(c): tags.append('<span class="cc-b cc-b-t">Weekends</span>')
    where = esc(c["a"]) + (f", {esc(c['c'])}" if show_city else "")
    ph = f' · <a href="tel:{tel(c["ph"])}">{esc(c["ph"])}</a>' if c["ph"] else ""
    rows = "".join(f"<tr><th>{d}</th><td>{esc(t)}</td></tr>" for d, t in week_rows(c["h"])) if c["h"] else ""
    note = f"<p>{esc(c['hn'])}</p>" if c["hn"] else ""
    hrs = (f'<details class="dr-hrs"><summary>Usual hours</summary><table>{rows}</table>{note}</details>'
           if rows else (f'<p class="cc-ages">{esc(c["hn"])}</p>' if c["hn"] else ""))
    lang = f'<span class="cc-ages">Also speaks: {esc(", ".join(c["l"]))}</span>' if c["l"] else ""
    web = f' · <a href="{esc(c["w"])}" rel="noopener nofollow" target="_blank">Website</a>' if c["w"] else ""
    return (f'<li><strong>{esc(c["n"])}</strong> {"".join(tags)}<br><span class="cc-where">{where}{ph}{web}</span>'
            f'<br><span class="cc-ages">{esc(c["how"])}</span>{(" " + lang) if lang else ""}{hrs}</li>')


def er_li(e, dist=None):
    wr = week_rows(e["h"]) if e["h"] else []
    same = wr and all(t == wr[0][1] for _, t in wr) and wr[0][1] != "Closed"
    hrs = "Open 24 hours" if e["h24"] else (f"Every day, {wr[0][1]}" if same else "; ".join(f"{d} {t}" for d, t in wr if t != "Closed") if wr else "Call ahead for hours")
    note = f' <span class="cc-ages">{esc(e["hn"])}</span>' if (not e["h24"] and e["hn"]) else ""
    d = f' <span class="cc-dist">{dist:.0f} km</span>' if dist is not None else ""
    kid = ' <span class="cc-b dr-b-kids">Children</span>' if e["k"] else ""
    ph = f' · <a href="tel:{tel(e["ph"])}">{esc(e["ph"])}</a>' if e["ph"] else ""
    return (f'<li><strong>{esc(er_label(e))}</strong>{kid}{d}<br><span class="cc-where">{esc(e["a"])}, {esc(e["c"])}{ph}</span>'
            f'<br><span class="cc-ages"><b>{esc(hrs)}</b> · {esc(e["org"])}</span>{note}</li>')


def city_card(c):
    l = BYCITY[c]
    w = sum(1 for x in l if x["m"] == "walk")
    return (f'<li><a href="/doctors/{CSLUG[c]}/"><strong>Walk-in clinics in {esc(c)}</strong>'
            f'<span>{len(l)} clinic{"s" if len(l) != 1 else ""} · {w} take walk-ins</span></a></li>')


def all_by_city():
    out = []
    for city in sorted(BYCITY):
        link = f' <a class="cc-more" href="/doctors/{CSLUG[city]}/">City page</a>' if city in CSLUG else ""
        out.append(f'<h3 class="sp-az-h" id="c-{slug(city)}">{esc(city)} ({len(BYCITY[city])}){link}</h3><ul class="cc-plain">'
                   + "".join(clinic_li(c) for c in BYCITY[city]) + "</ul>")
    return "".join(out)


def by_authority():
    rows = {}
    for city, l in BYCITY.items():
        a = authority(city)
        r = rows.setdefault(a, [0, 0, 0, 0])
        r[0] += len(l); r[1] += sum(1 for c in l if c["m"] == "walk"); r[2] += sum(1 for c in l if c["h"].get("Sun"))
    for e in ERS:
        rows.setdefault(AUTH_OF.get(e["org"], e["org"]), [0, 0, 0, 0])[3] += 1
    body = "".join(f"<tr><th>{esc(a)}</th><td data-l=\"Walk-in clinics\">{r[0]}</td><td data-l=\"Take walk-ins\">{r[1]}</td><td data-l=\"Open Sundays\">{r[2]}</td><td data-l=\"Emergency departments\">{r[3]}</td></tr>" for a, r in sorted(rows.items(), key=lambda x: -x[1][0]))
    return (f'<div class="dr-tablewrap tbl-scroll"><table class="dr-table"><caption>HealthLink BC\'s listings by health authority, checked {CHECKED}</caption>'
            f"<thead><tr><th>Health authority</th><th>Walk-in clinics</th><th>Take walk-ins</th><th>Open Sundays</th><th>Emergency departments</th></tr></thead><tbody>{body}</tbody></table></div>"
            "<p>Most listed walk-in clinics are in the Lower Mainland and Victoria. In much of the North and the Interior, the local hospital or health centre is where you go for same-day care, so call 8-1-1 to find out what's open near you.</p>")


def hub():
    walk = sum(1 for c in CLINICS if c["m"] == "walk")
    wk = sum(1 for c in CLINICS if weekend(c))
    pop = " ".join(f'<a class="sr-chip" href="/doctors/{CSLUG[c]}/">{esc(c)}</a>' for c in CITIES[:10])
    cr_h, cr_ld = crumbs([("Doctors and clinics", "")])
    body = f"""{hero("Find a doctor or walk-in clinic in B.C.", f"{len(CLINICS)} walk-in clinics and {len(ERS)} emergency departments on a map, plus how to get on the list for a family doctor.")}
<section class="sp-sec"><div class="wrap sp hub cc dr">
{EMERGENCY}
<div class="dr-two">
  <a class="dr-big" href="#tool"><strong>Need a doctor today?</strong><span>Find a walk-in clinic near you, open now or on the weekend.</span></a>
  <a class="dr-big dr-big-hcr" href="#hcr-h"><strong>No family doctor?</strong><span>Join B.C.'s waitlist, the Health Connect Registry.</span></a>
</div>
{trust()}
{tool_html()}
<p class="hub-pop"><span>Or browse a city:</span> {pop}</p>
<div class="cc-stats"><div><b>{len(CLINICS)}</b><span>walk-in clinics</span></div><div><b>{walk}</b><span>take walk-ins</span></div><div><b>{wk}</b><span>open weekends</span></div><div><b>{len(ERS)}</b><span>emergency departments</span></div></div>
{hcr_card()}
{ACCEPTING}
{other_care()}
<h2 id="steps">How to get a family doctor in B.C.</h2>
{steps_html()}
<h2 id="regions">Where the clinics are</h2>
{by_authority()}
<h2 id="cities">Walk-in clinics by city</h2>
<ul class="cc-cities">{"".join(city_card(c) for c in CITIES)}</ul>
<ul class="hub-tasks">
<li><a href="/childcare/"><strong>Daycare finder</strong><span>Licensed daycares and $10 a Day centres</span></a></li>
<li><a href="/schools/"><strong>School finder</strong><span>Find your catchment school</span></a></li>
<li><a href="/doctors/emergency-departments/"><strong>Emergency departments</strong><span>All {len(ERS)}, with hours</span></a></li></ul>
<details class="hub-az"><summary><h2 id="all-clinics">Every walk-in clinic, by city</h2></summary>
{all_by_city()}
</details>
<h2 id="faq">Questions parents ask</h2>
{faq_html(HUB_FAQ)}
{about_data()}
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "Walk-in clinics in B.C. by city", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{SITE}/doctors/{CSLUG[c]}/", "name": f"Walk-in clinics in {c}"} for i, c in enumerate(CITIES, 1)]}
    title = "Find a family doctor or walk-in clinic in B.C."
    desc = f"Find a walk-in clinic near you in B.C.: {len(CLINICS)} clinics on a map with hours, open now and weekend filters, emergency departments, and how to join the Health Connect Registry for a family doctor."
    return title, desc, lds(cr_ld, item, faq_ld(HUB_FAQ)) + f'<meta property="og:image" content="{HERO[0]}">\n', body


def near_ers(city, n=3):
    l = BYCITY[city]
    ctr = {"lat": sum(c["lat"] for c in l) / len(l), "lng": sum(c["lng"] for c in l) / len(l)}
    return sorted(((km(ctr, e), e) for e in ERS), key=lambda x: x[0])[:n]


def other_slugs(city):
    s = slug(city)
    out = {}
    for sec in ("schools", "childcare"):
        if os.path.exists(os.path.join(ROOT, sec, s, "index.html")):
            out[sec] = s
    return out


AUTH_HOME = {}
for _e in ERS:
    _m = re.match(r"^(https?://[^/]+)", _e.get("w") or "")
    if _m and _e["org"] not in AUTH_HOME and _e["org"] != "BC Children's Hospital":
        AUTH_HOME[_e["org"]] = _m.group(1) + "/"
AUTH_OF = {"Providence Health Care Society": "Vancouver Coastal Health", "BC Children's Hospital": "Vancouver Coastal Health"}


def authority(city):
    """The health authority that runs the emergency departments in or nearest to a city (from the ER file)."""
    orgs = [e["org"] for e in ERS if e["c"] == city]
    if not orgs:
        orgs = [near_ers(city, 1)[0][1]["org"]]
    a = max(set(orgs), key=orgs.count)
    return AUTH_OF.get(a, a)


def opens(c, days=DAYS[:5]):
    return [r[0] for d in days for r in c["h"].get(d, [])]


def closes(c, days=DAYS):
    return [r[1] if r[1] > r[0] else "24:00" for d in days for r in c["h"].get(d, [])]


def names(l, n=4):
    l = [x["n"] + (" (for youth)" if x.get("y") else "") for x in l]
    seen = []
    for x in l:
        if x not in seen:
            seen.append(x)
    return ", ".join(seen[:n]) + (f" and {len(seen) - n} more" if len(seen) > n else "")


def day_cell(c, d):
    r = c["h"].get(d)
    return ", ".join(f"{t12(a)}–{t12(b)}" for a, b in r) if r else "Closed"


def weekday_cell(c):
    cells = {day_cell(c, d) for d in DAYS[:5]}
    return cells.pop() if len(cells) == 1 else "Varies by day"


def local_facts(city):
    """Real numbers for this city, worked out from the clinics' own listings (not template text)."""
    l = BYCITY[city]
    walk = [c for c in l if c["m"] == "walk"]
    appt = [c for c in l if c["m"] == "appt"]
    virt = [c for c in l if c["m"] == "phone"]
    sat = [c for c in l if c["h"].get("Sat")]
    sun = [c for c in l if c["h"].get("Sun")]
    eve = [c for c in l if any(x >= "18:00" for x in closes(c))]
    early = sorted([c for c in l if opens(c)], key=lambda c: min(opens(c)))
    late = sorted([c for c in l if closes(c)], key=lambda c: max(closes(c)), reverse=True)
    line = [c for c in l if re.search(r"line up", c["how"], re.I)]
    from collections import Counter
    lang = Counter(x for c in l for x in c["l"]).most_common(4)
    wc = sum(c["wc"] for c in l)
    ners = near_ers(city, 6)
    kids = sorted(((km(_ctr(city), e), e) for e in ERS if e["k"]), key=lambda x: x[0])
    part = [(d, e) for d, e in ners[:4] if not e["h24"]]
    pts = []
    pts.append(f"<li><strong>Walking in:</strong> {len(walk)} of {len(l)} clinics {'takes' if len(walk) == 1 else 'take'} walk-ins without an appointment"
               + (f" ({esc(names(walk))})" if walk else "") + "."
               + (f" {len(appt)} {'asks' if len(appt) == 1 else 'ask'} you to call or book online for a same-day visit." if appt else "")
               + (f" {len(virt)} {'sees' if len(virt) == 1 else 'see'} patients only by phone or video." if virt else "") + "</li>")
    if early:
        e0, l0 = early[0], late[0]
        pts.append(f"<li><strong>Earliest and latest:</strong> {esc(e0['n'])} opens earliest on weekdays, at {t12(min(opens(e0)))}. "
                   f"{esc(l0['n'])} stays open latest, until {t12(max(closes(l0)))}.</li>")
    pts.append("<li><strong>Weekends:</strong> " + (f"{len(sat)} {'is' if len(sat) == 1 else 'are'} open on Saturday and {len(sun) or 'none'} on Sunday"
               + (f", including {esc(names(sun))} on Sunday" if sun else "") + "." if (sat or sun) else "none of the listed clinics has weekend hours, so on weekends try an urgent and primary care centre or call 8-1-1.") + "</li>")
    pts.append(f"<li><strong>Evenings:</strong> " + (f"{len(eve)} {'stays' if len(eve) == 1 else 'stay'} open past 6 PM on at least one day ({esc(names(eve))})." if eve else "none of the listed clinics stays open past 6 PM, so after hours your options are 8-1-1 or the emergency department.") + "</li>")
    if line:
        pts.append(f"<li><strong>Go early:</strong> {esc(names(line))} {'says' if len(line) == 1 else 'say'} to line up before opening to be seen.</li>")
    if lang:
        pts.append("<li><strong>Languages:</strong> besides English, doctors here speak " + ", ".join(f"{esc(x)} ({n} clinic{'s' if n != 1 else ''})" for x, n in lang) + ".</li>")
    pts.append(f"<li><strong>Access:</strong> {wc} of {len(l)} list wheelchair access.</li>")
    if kids:
        d, k = kids[0]
        pts.append(f"<li><strong>Children's emergency:</strong> the closest is {esc(er_label(k))}, about {d:.0f} km away. Any emergency department will see a child.</li>")
    if part:
        pts.append("<li><strong>Limited hours nearby:</strong> " + "; ".join(f"{esc(er_label(e))} isn't open around the clock" for _, e in part) + ". Check before you drive there at night.</li>")
    return '<ul class="sp-facts">' + "".join(pts) + "</ul>"


def _ctr(city):
    l = BYCITY[city]
    return {"lat": sum(c["lat"] for c in l) / len(l), "lng": sum(c["lng"] for c in l) / len(l)}


def hours_table(city):
    l = BYCITY[city]
    rows = "".join(f"<tr><th>{esc(c['n'])}<small>{esc(c['a'])}</small></th><td data-l=\"How you're seen\">{esc(MODE[c['m']][0])}</td><td data-l=\"Mon to Fri\">{esc(weekday_cell(c))}</td>"
                   f"<td data-l=\"Sat\">{esc(day_cell(c, 'Sat'))}</td><td data-l=\"Sun\">{esc(day_cell(c, 'Sun'))}</td></tr>" for c in l)
    return (f'<div class="dr-tablewrap tbl-scroll"><table class="dr-table"><caption>Usual hours of every walk-in clinic in {esc(city)}, from HealthLink BC</caption>'
            f"<thead><tr><th>Clinic</th><th>How you're seen</th><th>Mon to Fri</th><th>Sat</th><th>Sun</th></tr></thead><tbody>{rows}</tbody></table></div>")


def authority_block(city):
    a = authority(city)
    home = AUTH_HOME.get(a, "")
    link = f'<a href="{home}" rel="noopener" target="_blank">{esc(a)}</a>' if home else esc(a)
    own = [e for e in ERS if e["c"] == city]
    hosp = f" Its emergency department{'s' if len(own) != 1 else ''} in {esc(city)}: " + "; ".join(esc(er_label(e)) for e in own) + "." if own else ""
    return (f"<h2 id='authority'>Your health authority: {esc(a)}</h2>"
            f"<p>{esc(city)} is in {link}'s area, going by the emergency departments that serve it.{hosp} "
            f"{esc(a)} runs the public hospitals and public health services here. Its website lists local services, such as where to get children's routine vaccines, "
            f"and 8-1-1 can point you to the right one.</p>")


def city_page(city):
    l = BYCITY[city]
    walk = [c for c in l if c["m"] == "walk"]
    wk = sum(1 for c in l if weekend(c))
    ev = sum(1 for c in l if evening(c))
    ners = near_ers(city)
    cr_h, cr_ld = crumbs([("Doctors and clinics", "/doctors/"), (city, "")])
    o = other_slugs(city)
    links = []
    if o.get("childcare"): links.append(f'<li><a href="/childcare/{o["childcare"]}/"><strong>Daycares in {esc(city)}</strong><span>Licensed daycares on a map</span></a></li>')
    if o.get("schools"): links.append(f'<li><a href="/schools/{o["schools"]}/"><strong>Schools in {esc(city)}</strong><span>Ratings and catchment schools</span></a></li>')
    links.append('<li><a href="/doctors/emergency-departments/"><strong>All emergency departments</strong><span>Every one in B.C., with hours</span></a></li>')
    near = [c for c in CITIES if c != city and (c in METRO) == (city in METRO)][:8]
    faq = [
        (f"How many walk-in clinics are in {city}?",
         f"HealthLink BC's list has {len(l)} walk-in clinic{'s' if len(l) != 1 else ''} in {city}, checked {CHECKED}. {len(walk)} of them take walk-ins without an appointment; the rest ask you to call or book first, or see you by phone or video."),
        (f"How do I find a family doctor in {city}?",
         f"Join the <a href='{HCR_INFO}' rel='noopener' target='_blank'>Health Connect Registry</a> online or by calling 8-1-1. When a family doctor or nurse practitioner in your community has room, the local team contacts you. Calling family practices in {city} to ask about waitlists can help too."),
        (f"Which walk-in clinics in {city} are open on weekends?",
         (f"Going by their usual hours, {len([c for c in l if c['h'].get('Sat')])} are open on Saturday and {len([c for c in l if c['h'].get('Sun')])} on Sunday: "
          + "; ".join(f"{esc(c['n'])} ({esc(c['a'])}): Saturday {day_cell(c, 'Sat')}, Sunday {day_cell(c, 'Sun')}" for c in l if weekend(c)) + ". Call first, since weekend hours often change."
          ) if any(weekend(c) for c in l) else f"None of the {len(l)} walk-in clinics HealthLink BC lists in {city} has weekend hours. Try an urgent and primary care centre, call 8-1-1, or go to emergency if it can't wait."),
        (f"Which clinic in {city} takes walk-ins without an appointment?",
         (f"These {len(walk)} say no appointment is needed: " + "; ".join(f"{esc(c['n'])}, {esc(c['a'])}" for c in walk) + ". Others ask you to book a same-day visit first.")
         if walk else f"None of the listed clinics in {city} takes walk-ins without booking. Call or book online for a same-day visit."),
        (f"Which hospital emergency is closest to {city}?",
         f"Going by distance from {city}'s clinics: " + "; ".join(f"{esc(er_label(e))}, {esc(e['a'])} (about {d:.0f} km, {'open 24 hours' if e['h24'] else 'limited hours'})" for d, e in ners) + ". In an emergency, call 9-1-1."),
        HUB_FAQ[1],
    ]
    body = f"""{hero(f"Walk-in clinics in {esc(city)}", f"{len(l)} clinics on a map with their usual hours, the nearest emergency departments, and how to get a family doctor in {esc(city)}.", cr_h)}
<section class="sp-sec"><div class="wrap sp hub cc dr">
{EMERGENCY}
{trust()}
<div class="cc-stats"><div><b>{len(l)}</b><span>walk-in clinics</span></div><div><b>{len(walk)}</b><span>take walk-ins</span></div><div><b>{wk}</b><span>open weekends</span></div><div><b>{ev}</b><span>open evenings</span></div></div>
{tool_html(city)}
{hcr_card(city)}
<h2 id="local">Walk-in clinics in {esc(city)} at a glance</h2>
{local_facts(city)}
{hours_table(city)}
<h2 id="all">Every walk-in clinic in {esc(city)}</h2>
<ul class="cc-plain">{"".join(clinic_li(c) for c in l)}</ul>
<h2 id="er">Nearest emergency departments</h2>
<p>For anything life-threatening, call 9-1-1. These are the closest emergency departments to {esc(city)}'s clinics, as the crow flies.</p>
<ul class="cc-plain">{"".join(er_li(e, d) for d, e in ners)}</ul>
{authority_block(city)}
{other_care()}
<ul class="hub-tasks">{"".join(links)}</ul>
<h2 id="faq">Questions parents ask</h2>
{faq_html(faq)}
<p class="sp-cities"><strong>Nearby:</strong> {" · ".join(f'<a href="/doctors/{CSLUG[c]}/">{esc(c)}</a>' for c in near)} · <a href="/doctors/">All of B.C.</a></p>
{about_data()}
</div></section>
"""
    items = [{"@type": "ListItem", "position": i, "item": {"@type": "MedicalClinic", "name": c["n"],
              "address": {"@type": "PostalAddress", "streetAddress": c["a"], "addressLocality": city, "postalCode": c["p"], "addressRegion": "BC", "addressCountry": "CA"},
              **({"telephone": c["ph"]} if c["ph"] else {}), **({"url": c["w"]} if c["w"] else {}),
              "geo": {"@type": "GeoCoordinates", "latitude": c["lat"], "longitude": c["lng"]}}} for i, c in enumerate(l, 1)]
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Walk-in clinics in {city}", "numberOfItems": len(l), "itemListElement": items}
    title = f"Walk-in clinics in {city} and how to find a family doctor"
    desc = f"Find a walk-in clinic in {city}: {len(l)} clinics on a map with usual hours, which take walk-ins, the nearest emergency departments, and how to join B.C.'s family doctor waitlist."
    return title, desc, lds(cr_ld, item, faq_ld(faq)), body


def er_page():
    groups = {}
    for e in ERS:
        groups.setdefault(e["org"], []).append(e)
    order = sorted(groups, key=lambda g: (-len(groups[g]), g))
    kids = [e for e in ERS if e["k"]]
    part = sum(1 for e in ERS if not e["h24"])
    jump = " ".join(f'<a class="sr-chip" href="#g-{slug(g)}">{esc(g)} ({len(groups[g])})</a>' for g in order)
    sect = "".join(f'<h2 id="g-{slug(g)}">{esc(g)}</h2><ul class="cc-plain">' + "".join(er_li(e) for e in sorted(groups[g], key=lambda e: e["c"])) + "</ul>" for g in order)
    cr_h, cr_ld = crumbs([("Doctors and clinics", "/doctors/"), ("Emergency departments", "")])
    faq = [HUB_FAQ[5],
           ("Is there a children's emergency department in B.C.?",
            "Yes. HealthLink BC lists " + " and ".join(f"{esc(er_label(e))} ({esc(e['a'])}, {esc(e['c'])})" for e in kids) +
            ". Any emergency department will see a child. In an emergency, go to the nearest one or call 9-1-1."),
           ("Are all emergency departments open 24 hours?",
            f"No. {part} of B.C.'s {len(ERS)} emergency departments aren't listed by HealthLink BC as open 24 hours, mostly in small communities, and rural hours can change at short notice. Call ahead, or call 8-1-1, before you drive to one.")]
    body = f"""{hero("Emergency departments in B.C.", f"All {len(ERS)} hospital emergency departments, by health authority, with their hours. In an emergency, call 9-1-1.", cr_h)}
<section class="sp-sec"><div class="wrap sp hub cc dr">
{EMERGENCY}
{trust()}
<p>Go to emergency for anything life-threatening. For something that can wait a few hours, a <a href="/doctors/">walk-in clinic</a> or an <a href="{UPCC_URL}" rel="noopener" target="_blank">urgent and primary care centre</a> is usually faster. {part} emergency departments, mostly in small towns, aren't open around the clock, and HealthLink BC says rural hours can change, so call ahead.</p>
<p class="hub-pop"><span>Jump to:</span> {jump}</p>
{sect}
<h2 id="faq">Questions parents ask</h2>
{faq_html(faq)}
{about_data()}
</div></section>
"""
    title = "Emergency departments in B.C.: every hospital ER with hours"
    desc = f"All {len(ERS)} hospital emergency departments in B.C. by health authority, with addresses, phone numbers and hours, including children's emergency care. In an emergency, call 9-1-1."
    return title, desc, lds(cr_ld, faq_ld(faq)), body


def build_all(write, head, header, footer):
    if not DATA:
        return []
    finder_json()
    pages = [("/doctors/", hub()), ("/doctors/emergency-departments/", er_page())] + [(f"/doctors/{CSLUG[c]}/", city_page(c)) for c in CITIES]
    for path, (t, d, x, b) in pages:
        write(path, head(t, d, path, CSS_LINK() + x) + header("/doctors/") + b + footer())
        PATHS.append(path)
        MOD[path] = META["checked"]
    return PATHS
