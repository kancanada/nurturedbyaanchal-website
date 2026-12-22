"""Lasting school guides for parents (/schools/guides/...) and the ratings method page (/schools/how-ratings-work/).
Added by Claude on Dec 20, 2026 (schools Brief 4). Built from schools_page.py's data, so district dates and
counts update when that data does. See CLAUDE-CHANGES.md.

AANCHAL: each guide has an "aanchal" field. It's empty on purpose. When Aanchal writes her own experience for a
guide, put it there (plain text, paragraphs separated by a blank line) and it shows as "From Aanchal" on the page.
Nothing shows while it's empty."""
import html, json

CHECKED = "December 20, 2026"          # when the sourced facts on these pages were last checked
REG_CHECKED = "Dec 12 to 17, 2026"     # when the district dates in schools_page.REG were checked (see the comment there)


def _a(u, t):
    return f'<a href="{html.escape(u)}" rel="noopener" target="_blank">{t}</a>'


GOV_K = "https://www2.gov.bc.ca/gov/content/education-training/k-12/support/full-day-kindergarten"
GOV_FR = "https://www2.gov.bc.ca/gov/content/education-training/k-12/support/learn-in-french/kindergarten-to-grade-12/kindergarten-to-grade-12-compare-french-programs"
GOV_GRANTS = "https://www2.gov.bc.ca/gov/content/education-training/k-12/administration/legislation-policy/independent-schools/grants-to-independent-schools"
ABBY_P18 = "https://www.abbyschools.ca/policy-18-school-catchment-areas"
DELTA_NC = "https://www.deltasd.bc.ca/policies-procedures/non-catchment-and-non-district-students/"
VSB_FEES = "https://media.vsb.bc.ca/media/Default/medialib/ap_505_student_fees_charges_and_financial_hardship.ef9acc14554.pdf"


def _district_cities(SP, district):
    """City pages whose public schools are mostly in this district (for 'see the schools' links)."""
    out = []
    for c in SP.CITY_PAGES:
        ds = [x["d"] for x in SP.BYCITY[c] if x["t"] == "P"]
        if ds and max(set(ds), key=ds.count) == district and len(SP.BYCITY[c]) >= 3:
            out.append(c)
    return out[:4]


def _city_links(SP, cities):
    return " · ".join(f'<a href="/schools/{SP.CSLUG[c]}/">{html.escape(c)} schools</a>' for c in cities if c in SP.CSLUG)


def guides(SP):
    """[(slug, dict)] built fresh from the schools data."""
    G = []
    nxt = SP.NEXT                                  # e.g. 2026-27, the school year the rankings are for
    kyear = int(SP.META["last"][:4]) + 2           # kindergarten year these dates are for (2027)
    born = kyear - 5

    # ---------- 1. Kindergarten registration ----------
    rows = []
    for dn, (name, lines) in sorted(SP.REG.items(), key=lambda kv: kv[1][0]):
        cities = _district_cities(SP, max(({x["d"] for x in SP.SCHOOLS if x["t"] == "P" and x.get("dn") and int(x["dn"]) == dn} or {name}), key=len))
        import kindergarten_hub as _KH
        _kl = _KH.district_link(dn)
        rows.append(f'<tr><th scope="row">' + (f'<a href="{_kl[0]}">{html.escape(name)}</a>' if _kl else html.escape(name)) + f'</th><td>{"<br>".join(lines)}'
                    + (f'<br><span class="sr-sub">{_city_links(SP, cities)}</span>' if cities else "")
                    + f'</td><td class="sr-sub">Checked {REG_CHECKED}</td></tr>')
    G.append(("kindergarten-registration-bc", dict(
        title=f"Kindergarten registration in B.C. for {kyear}-{str(kyear + 1)[2:]}: dates by district",
        short="Kindergarten registration",
        desc=f"When and how to register for kindergarten in B.C. for September {kyear}: dates for {len(rows)} school districts, catchment schools, choice programs and what to bring.",
        lead=f"If your child was born in {born}, they can start kindergarten in September {kyear}. Every B.C. school district sets its own registration dates. Our kindergarten registration hub now has a page for every district; the main ones are summarized below.",
        sections=[
            ("Every district on its own page",
             '<p><a class="btn" href="/schools/kindergarten-registration/">Kindergarten registration in every B.C. district</a></p>'
             '<p>Dates, what to bring, catchment rules and French immersion lotteries for all 60 school districts, checked on each district\'s own website.</p>'),
            ("Who can start kindergarten",
             f'<p>Children in B.C. can start kindergarten in September of the year they turn five, so children born in {born} can start in September {kyear}. '
             f'Full-day kindergarten is available to every eligible five-year-old, and children must be registered for school or homeschooling by the year they turn six '
             f'({_a(GOV_K, "Province of B.C.")}, checked {CHECKED}).</p>'),
            (f"Registration dates by district for {kyear}-{str(kyear + 1)[2:]}",
             '<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">District</th><th scope="col">Key dates and where to register</th><th scope="col">Checked</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table></div>'
             '<p class="sp-sub">Each date links to the district page it came from. Districts sometimes change dates, so confirm on the district\'s site before you apply.</p>'),
            ("How registration usually works",
             '<ul class="sp-facts"><li><strong>Start with your catchment school.</strong> Most districts register children at the school for their home address first. '
             '<a href="/schools/guides/catchment-and-cross-boundary/">How catchments work</a>.</li>'
             '<li><strong>Choice programs often come first.</strong> French immersion, Montessori and other programs of choice usually have their own, earlier window, and many use a lottery. '
             '<a href="/schools/guides/french-immersion-bc/">French immersion in B.C.</a>.</li>'
             '<li><strong>Have your documents ready.</strong> Districts ask for proof of your child\'s age and your address, among other documents. '
             'Each district publishes its own list, so check the district page in the table.</li>'
             '<li><strong>Visit if you can.</strong> Our <a href="/schools/guides/how-to-tour-a-school/">school tour checklist</a> has the questions worth asking.</li></ul>'),
        ],
        sources=[("Province of B.C.: Full-day kindergarten", GOV_K), ("Each school district's registration page (linked in the table)", "/schools/")],
        related=[("Kindergarten registration hub: every district", "/schools/kindergarten-registration/"), ("Kindergarten registration 2027: news story", "/news/kindergarten-registration-2027-bc-dates-by-school-district/"),
                 ("Metro Vancouver kindergarten dates", "/news/kindergarten-registration-2027-metro-vancouver-dates-by-district/"),
                 ("Packing lunch for kindergarten? Lunchbox recipes", "/recipes/lunchbox/")],
        aanchal="")))

    # ---------- 2. French immersion ----------
    fi_pub = [x for x in SP.SCHOOLS if x["fi"] and x["t"] == "P"]
    by_city = {}
    for x in fi_pub:
        if x["c"] in SP.CSLUG:
            by_city[x["c"]] = by_city.get(x["c"], 0) + 1
    topc = sorted(by_city, key=lambda c: -by_city[c])[:10]
    fi_rows = "".join(f'<li><a href="/schools/{SP.CSLUG[c]}/">{html.escape(c)}</a>: {by_city[c]} elementary schools with French immersion</li>' for c in topc)
    lot = []
    for dn in (41, 36, 43, 45, 73, 61, 68, 62, 23):
        if dn in SP.REG:
            nm, lines = SP.REG[dn]
            fr = [l for l in lines if "French" in l or "choice" in l.lower()]
            if fr:
                lot.append(f'<li><strong>{html.escape(nm)}:</strong> {fr[0]}</li>')
    G.append(("french-immersion-bc", dict(
        title="French immersion in B.C.: how it works and how to get a spot",
        short="French immersion",
        desc="Early and late French immersion in B.C. explained: when it starts, how districts fill spots, the Francophone program, and which cities have the most immersion schools.",
        lead="French immersion is a public school program for children who don't speak French at home. Most of the school day is taught in French, and spots are limited in many districts.",
        sections=[
            ("The French programs in B.C. schools",
             f'<ul class="sp-facts"><li><strong>Early French immersion</strong> starts in kindergarten or Grade 1 and can continue to Grade 12.</li>'
             f'<li><strong>Late French immersion</strong> starts in Grade 6 and can continue to Grade 12.</li>'
             f'<li><strong>The Francophone program</strong> is a different thing: it is for children whose parents qualify under Section 23 of the Canadian Charter of Rights and Freedoms, '
             f'and only the Conseil scolaire francophone de la Colombie-Britannique offers it.</li>'
             f'<li><strong>Core French</strong> is a French class within an English program, usually from Grade 5.</li></ul>'
             f'<p class="sp-sub">Source: {_a(GOV_FR, "Province of B.C., compare French programs")}, checked {CHECKED}.</p>'),
            ("How districts fill immersion spots",
             '<p>Most districts take immersion applications in a short window, often before regular kindergarten registration, and use a random draw when there are more children than spots. '
             'Applying on the first day usually doesn\'t help where there is a lottery. Here is what some districts have published for the coming school year:</p>'
             f'<ul class="sp-facts">{"".join(lot)}</ul><p class="sp-sub">From each district\'s own website, checked {REG_CHECKED}. '
             '<a href="/schools/guides/kindergarten-registration-bc/">All kindergarten dates by district</a>.</p>'),
            ("Where the immersion schools are",
             f'<p>{len(fi_pub)} public elementary schools in our rankings offer French immersion, according to the province\'s school list. The cities with the most:</p><ul class="sp-facts">{fi_rows}</ul>'
             '<p>On every city page, French immersion schools are marked, and on the <a href="/schools/#tool">school search</a> you can filter for them.</p>'),
            ("Questions worth asking before you apply",
             '<ul class="sp-facts"><li>Is the immersion program at your catchment school, or would your child travel to another school?</li>'
             '<li>Is there a sibling priority, and does it apply to immersion?</li><li>What support is there if your child struggles with reading in French or English?</li>'
             '<li>If you don\'t get a spot, is there a waitlist, and how long does it stay open?</li></ul>'),
        ],
        sources=[("Province of B.C.: Compare French programs", GOV_FR), ("Each district's French immersion page (linked above)", "/schools/guides/kindergarten-registration-bc/")],
        related=[],
        aanchal="")))

    # ---------- 3. Catchment and cross-boundary ----------
    dname = {int(x["dn"]): x["d"] for x in SP.SCHOOLS if x["t"] == "P" and x.get("dn") and x.get("d")}
    loc = sorted(((dname.get(int(k)) or SP.REG.get(int(k), (f"School District {int(k)}",))[0], u) for k, u in SP.CATCH.items()), key=lambda t: str(t[0]))
    G.append(("catchment-and-cross-boundary", dict(
        title="School catchments and cross-boundary requests in B.C., explained",
        short="Catchments and cross-boundary",
        desc="How B.C. school catchments work, who gets priority for a spot, how cross-boundary (out-of-catchment) requests work and how to check your catchment school.",
        lead="Your catchment school is the public school whose area includes your home address. It is usually the school where your child has the strongest claim to a spot.",
        sections=[
            ("Who gets priority for a spot",
             f'<p>B.C.\'s School Act (section 74.1) sets enrolment priorities for public schools, and each district spells them out in its own policy. The order is similar across districts. '
             f'Abbotsford\'s policy, for example, puts children in this order ({_a(ABBY_P18, "Abbotsford Policy 18")}, checked {CHECKED}):</p>'
             '<ol class="sp-facts"><li>Catchment children who attended the school last year</li><li>Their brothers and sisters</li><li>New catchment children</li>'
             '<li>Children from elsewhere in the district who are re-applying</li><li>Brothers and sisters of non-catchment children at the school</li>'
             '<li>New children from elsewhere in the district</li><li>Children from outside the district</li></ol>'
             f'<p>Delta uses a similar order, with siblings moving a child up within each group ({_a(DELTA_NC, "Delta School District")}, checked {CHECKED}).</p>'),
            ("Cross-boundary (out-of-catchment) requests",
             '<ul class="sp-facts"><li><strong>You can ask for another school.</strong> Districts call this a cross-boundary, out-of-catchment or school choice request.</li>'
             '<li><strong>It depends on space.</strong> Catchment children are placed first, so popular schools can be full before any cross-boundary request is looked at.</li>'
             '<li><strong>Timing matters.</strong> Most districts take requests in a set window, often the same as kindergarten registration, and late requests go to the back.</li>'
             '<li><strong>Transport is usually yours.</strong> If your child goes to a school outside your catchment, plan for getting there yourself.</li>'
             '<li><strong>A spot may need renewing.</strong> Some districts approve non-catchment spots one year at a time.</li></ul>'),
            ("How to check your catchment school",
             '<p>In Surrey and Vancouver, type your address into our <a href="/schools/#tool">school search</a> to see your catchment school. For other districts, use the district\'s own lookup:</p>'
             '<ul class="sp-cols">' + "".join(f'<li>{_a(u, html.escape(str(n)))}</li>' for n, u in loc) + '</ul>'
             '<p class="sp-sub">Catchment boundaries can change from year to year. The district\'s own lookup is the final word.</p>'),
        ],
        sources=[("Abbotsford School District: Policy 18, School Catchment Areas", ABBY_P18), ("Delta School District: Non-catchment and non-district students", DELTA_NC)],
        related=[("Kindergarten registration by district", "/schools/guides/kindergarten-registration-bc/")],
        aanchal="")))

    # ---------- 4. How to tour a school ----------
    G.append(("how-to-tour-a-school", dict(
        title="How to tour a school: a checklist for parents",
        short="How to tour a school",
        desc="A school tour checklist for B.C. parents: what to look for and the questions to ask about learning, support, the school day, before and after school care and the community.",
        lead="Test scores tell you one thing. A visit tells you how the school feels. Here is a checklist to take with you, on your phone or printed.",
        sections=[
            ("Before you go",
             '<ul class="sp-check"><li>Read the school\'s page on this site: its rating, how it changed each year and what parents should know.</li>'
             '<li>Check that your address is in the catchment, or how cross-boundary requests work. <a href="/schools/guides/catchment-and-cross-boundary/">Catchments explained</a>.</li>'
             '<li>Write down the two or three things that matter most for your child.</li></ul>'),
            ("Learning",
             '<ul class="sp-check"><li>How big are the classes in kindergarten and the early grades?</li><li>How do teachers help a child who is ahead, and a child who needs more time?</li>'
             '<li>What programs are offered: French immersion, music, outdoor learning, a choice program?</li><li>How often will I hear how my child is doing, and how?</li></ul>'),
            ("Support",
             '<ul class="sp-check"><li>What support is there for children learning English?</li><li>How does the school support children with diverse needs, and who do I talk to?</li>'
             '<li>Is there a counsellor, and how often are they at the school?</li></ul>'),
            ("The school day",
             '<ul class="sp-check"><li>What are the start and end times, and is there a gentle start for kindergarten?</li><li>Is there before and after school care on site or nearby, and is there a waitlist?</li>'
             '<li>How does drop-off and pick-up work?</li><li>What happens at lunch and recess?</li></ul>'),
            ("Community",
             '<ul class="sp-check"><li>Is there an active parent advisory council (PAC), and how do new families join in?</li><li>What clubs, sports and events are there for younger children?</li>'
             '<li>How does the school welcome new families in September?</li></ul>'),
            ("While you're there, notice",
             '<ul class="sp-check"><li>How staff and children talk to each other in the hallways.</li><li>Children\'s work on the walls.</li><li>The playground, the library and the washrooms.</li></ul>'),
            ("After the visit",
             '<ul class="sp-check"><li>Write down your first impression the same day.</li><li>Talk to a family whose child goes there, if you can.</li>'
             '<li>Compare up to three schools side by side with our <a href="/schools/compare/">compare tool</a>.</li></ul>'),
        ],
        sources=[], related=[("How ratings work", "/schools/how-ratings-work/")],
        aanchal="")))

    # ---------- 5. Public vs independent costs ----------
    tu = []
    for x in SP.SCHOOLS:
        a = SP.ADM.get(x["slug"])
        if x["t"] == "I" and a and x["c"] in SP.METRO:
            f = next((f for f in a["facts"] if f["topic"] == "tuition" and "$" in f["text"] and "international" not in f["text"].lower()), None)
            if f:
                tu.append((x, f))
    tu = sorted(tu, key=lambda t: t[0]["n"])[:10]
    tu_rows = "".join(f'<li><a href="{SP.surl(x)}">{html.escape(x["n"])}</a> ({html.escape(x["c"])}): {html.escape(f["text"])} {_a(f["source"], "school website")}</li>' for x, f in tu)
    n_tu = sum(1 for x in SP.SCHOOLS if x["t"] == "I" and any(f["topic"] == "tuition" for f in (SP.ADM.get(x["slug"]) or {}).get("facts", [])))
    G.append(("public-vs-independent-school-costs", dict(
        title="Public vs independent schools in B.C.: what they cost",
        short="Public vs independent costs",
        desc="What public and independent (private) elementary schools cost in B.C.: what public schools must provide free, the fees they can charge, how independent schools are funded, and real tuition examples.",
        lead="Public schools in B.C. don't charge tuition to B.C. residents. Independent schools do, and the range is wide. Here is what you pay for in each.",
        sections=[
            ("Public schools",
             f'<p>Instruction and the materials a child needs to take part in the program are free. Districts can charge for some extras. Vancouver\'s fee procedure, for example, '
             f'allows charges for personal school supplies, a musical instrument for a child\'s own use, optional trips and events, specialty academies and extracurricular activities '
             f'({_a(VSB_FEES, "Vancouver School Board AP 505")}, checked {CHECKED}). Every district must publish its fees, so ask your school for its list.</p>'
             '<p>Before and after school care is run separately, usually by a licensed child care provider, and has its own fees.</p>'),
            ("Independent schools",
             f'<p>Independent schools set their own tuition. Some receive provincial grants: Group 1 schools get 50% of the local school district\'s per-student grant and Group 2 schools get 35%. '
             f'Only Group 1 and 2 schools can receive grants ({_a(GOV_GRANTS, "Province of B.C.")}, checked {CHECKED}). That is one reason tuition ranges so widely, as the examples below show.</p>'),
            ("Tuition examples in Metro Vancouver",
             f'<p>From each school\'s own website, for day students who live in B.C. Fees change every year, so confirm with the school.</p><ul class="sp-facts">{tu_rows}</ul>'
             f'<p class="sp-sub">{n_tu} independent school pages on this site show tuition where the school publishes it, under "Cost and how to apply".</p>'),
            ("Costs that apply to both",
             '<ul class="sp-facts"><li>Before and after school care</li><li>School supplies, field trips and hot lunch programs</li><li>Uniforms, at many independent schools</li>'
             '<li>Application fees, deposits and building or capital fees at many independent schools</li><li>Transport, if the school isn\'t close to home</li></ul>'),
        ],
        sources=[("Province of B.C.: Grants to independent schools", GOV_GRANTS), ("Vancouver School Board: AP 505 Student fees and charges", VSB_FEES)],
        related=[("All independent schools by city", "/schools/#cities")],
        aanchal="")))
    return G


def _aanchal(g):
    t = (g.get("aanchal") or "").strip()
    if not t:
        return ""
    paras = "".join(f"<p>{html.escape(p)}</p>" for p in t.split("\n\n") if p.strip())
    return f'<aside class="sp-note"><h2>From Aanchal</h2>{paras}</aside>'


def guide_page(SP, slug, g, all_guides):
    cr_html, cr_ld = SP.crumbs([("School rankings", "/schools/"), ("Guides", "/schools/guides/"), (g["short"], "")])
    secs = "".join(f"<h2>{html.escape(h)}</h2>{b}" for h, b in g["sections"])
    srcs = "".join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(l)}</a></li>' for l, u in g["sources"])
    more = "".join(f'<li><a href="/schools/guides/{s}/">{html.escape(o["short"])}</a></li>' for s, o in all_guides if s != slug)
    rel = "".join(f'<li><a href="{u}">{html.escape(l)}</a></li>' for l, u in g.get("related", []))
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>{html.escape(g["title"])}</h1>
<p class="sp-sub">Updated {CHECKED}</p>
<p class="sp-intro">{html.escape(g["lead"])}</p>
{secs}
{_aanchal(g)}
{f'<h2>Sources</h2><ul class="sources">{srcs}</ul>' if srcs else ''}
<h2>More guides for parents</h2><ul class="sp-facts">{more}{rel}</ul>
{SP.remind_html("your district") if slug in ("kindergarten-registration-bc", "french-immersion-bc") else ''}
<p><a href="/schools/">Search and compare B.C. schools</a></p>
</div></section>
"""
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"], "dateModified": "2026-12-20", "datePublished": "2026-12-20",
          "author": {"@type": "Person", "name": "Aanchal Bathija", "url": "https://nurturedbyaanchal.com/about/"},
          "publisher": {"@type": "Organization", "name": "Nurtured by Aanchal", "logo": {"@type": "ImageObject", "url": "https://nurturedbyaanchal.com/favicon.png"}},
          "mainEntityOfPage": f"https://nurturedbyaanchal.com/schools/guides/{slug}/"}
    title = g["title"] if len(g["title"]) <= 60 else g["title"].split(":")[0]
    return title, SP.md(g["desc"], 158), cr_ld + f'<script type="application/ld+json">{json.dumps(ld)}</script>\n', body


def guides_index(SP, all_guides):
    cr_html, cr_ld = SP.crumbs([("School rankings", "/schools/"), ("Guides", "")])
    items = "".join(f'<li class="sp-guide"><a href="/schools/guides/{s}/"><strong>{html.escape(g["title"])}</strong></a><span class="sr-sub">{html.escape(g["desc"])}</span></li>' for s, g in all_guides)
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>School guides for B.C. parents</h1>
<p class="sp-sub">Plain answers to the questions parents ask most when choosing a school, with every source linked.</p>
<ul class="sp-guides">{items}<li class="sp-guide"><a href="/schools/how-ratings-work/"><strong>How our school ratings work</strong></a><span class="sr-sub">The data, the formula with a worked example, and what test scores can't tell you.</span></li></ul>
<p><a href="/schools/">Search and compare B.C. schools</a></p>
</div></section>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": "School guides for B.C. parents",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": f"https://nurturedbyaanchal.com/schools/guides/{s}/", "name": g["title"]} for i, (s, g) in enumerate(all_guides, 1)]}
    return ("School guides for B.C. parents", "Guides for B.C. parents: kindergarten registration dates, French immersion, catchments, touring a school and what public and independent schools cost.",
            cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n', body)


def ratings_page(SP):
    """/schools/how-ratings-work/: data, formula, one worked example from live data, rules, limits, licence."""
    M = SP.META
    N = M["n"]
    ry = [y[:4] for y in M["rankyears"]]
    # worked example: a well-known school with results in every test and year, else the median school
    ex = next((x for x in SP.SCHOOLS if x["slug"] == "queen-elizabeth-elementary-vancouver"), None) or sorted(SP.SCHOOLS, key=lambda x: x["r"])[N // 2]
    p = M["prov"]
    gaps = [(lab, ex["cl"][k], p[k], ex["cl"][k] - p[k]) for k, lab in SP.TESTS if k in ex["cl"]]
    g_last = sum(g for *_, g in gaps) / len(gaps) if gaps else 0
    yr = [(f"{y}-{str(int(y) + 1)[2:]}", ex["tr"][y]) for y in ry if y in ex["tr"]]
    above = sum(1 for x in SP.SCHOOLS if x["s"] > ex["s"])
    rows = "".join(f'<tr><th scope="row">{l}</th><td>{a}</td><td>{b}</td><td>{SP.sgn(g)}</td></tr>' for l, a, b, g in gaps)
    yrows = "".join(f'<tr><th scope="row">{l}</th><td>{SP.sgn(v)}</td></tr>' for l, v in yr)
    nm = html.escape(ex["n"])
    R = SP.RULES
    _ok = [x for x in SP.SCHOOLS if x["ex"] >= R.SMALL]
    _cnt = {k: sum(1 for x in _ok if R.band(x["s"]) == k) for _, k, *_ in R.BANDS}
    _rng = {"wa": f"{R.BANDS[0][0]} points or more above", "a": f"{R.BANDS[1][0]} to {R.BANDS[0][0] - 1} points above",
            "av": f"within {R.BANDS[1][0]} points either way", "b": f"{R.BANDS[1][0]} to {R.BANDS[0][0] - 1} points below", "wb": f"{R.BANDS[0][0]} points or more below"}
    wrows = "".join(f'<tr><th scope="row"><span class="sr-v v-{k}">{w}</span></th><td>{_rng[k]}</td><td>{_cnt[k]:,}</td></tr>' for _, k, w, *_ in R.BANDS)
    wrows += f'<tr><th scope="row"><span class="sr-v v-few">{R.FEW}</span></th><td>fewer than {R.SMALL} students expected to write</td><td>{len(SP.SCHOOLS) - len(_ok):,}</td></tr>'
    cr_html, cr_ld = SP.crumbs([("School rankings", "/schools/"), ("How ratings work", "")])
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>How our B.C. school ratings work</h1>
<p class="sp-sub">Updated {CHECKED}. Ratings for {SP.NEXT}, using results from {SP._yl(M["rankyears"][0])} to {SP._yl(M["last"])}.</p>
<p class="sp-intro">Every rating on this site comes from one public source and one simple formula. This page shows both, with a worked example you can check by hand.</p>
<h2>The data</h2>
<p>Every fall, all Grade 4 and Grade 7 students in B.C. public and independent schools write the same reading and math tests, the Foundation Skills Assessment (FSA). The B.C. Ministry of Education and Child Care publishes each school's average score in each test as open data. We use the school-level results for all students, from the {M["years"][0]}-{str(int(M["years"][0]) + 1)[2:]} school year onward, and the province's school list for names, addresses and programs.</p>
<p>Scores are points, not percentages. A typical B.C. student scores around 470.</p>
<h2>The formula</h2>
<ol class="sp-facts"><li><strong>Gap in each test:</strong> for each of the four tests (Grade 4 reading, Grade 4 math, Grade 7 reading, Grade 7 math), the school's average score minus the B.C. average that year.</li>
<li><strong>School score:</strong> the average of those gaps over the last three school years ({", ".join(f"{y}-{str(int(y) + 1)[2:]}" for y in ry)}). Schools with only Grade 4 use their Grade 4 tests.</li>
<li><strong>Rank:</strong> schools are ordered by score. A school's rank is 1 plus the number of schools with a higher score, so schools with the same score share a rank.</li>
<li><strong>Rating out of 10:</strong> rating = 10 × (number of schools − rank) ÷ (number of schools − 1), rounded to one decimal. The top school gets 10.0 and the bottom gets 0.0. A rating of 5.0 is the B.C. middle.</li></ol>
<h2>Worked example: {nm}</h2>
<p><strong>Step 1.</strong> In fall {M["last"][:4]}, {nm}'s students scored:</p>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">Test</th><th scope="col">School average</th><th scope="col">B.C. average</th><th scope="col">Gap</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>The average of those gaps is {SP.sgn(g_last)} points for {SP._yl(M["last"])}.</p>
<p><strong>Step 2.</strong> Doing the same for each of the three years gives:</p>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">School year</th><th scope="col">Average gap</th></tr></thead><tbody>{yrows}</tbody></table></div>
<p>Averaging every test gap across the three years gives a school score of {SP.sgn(ex["s"])} points. (Averaging the three yearly numbers above gives almost the same result; small differences come from rounding.)</p>
<p><strong>Step 3.</strong> {above:,} of the {N:,} ranked schools have a higher score, so {nm} ranks #{ex["r"]:,}.</p>
<p><strong>Step 4.</strong> Rating = 10 × ({N:,} − {ex["r"]:,}) ÷ ({N:,} − 1) = {10 * (N - ex["r"]) / (N - 1):.2f}, which rounds to <strong>{SP.rt(ex)} out of 10</strong>. That is the number on <a href="{SP.surl(ex)}">{nm}'s page</a>.</p>
<h2 id="words">The words on the school finder</h2>
<p>On the <a href="/schools/">school finder</a> we describe each school in words instead of the number out of 10, because the number comes from rank and can make small differences look big. The words use the school score from the formula above: how far the school's average is from the B.C. average, over three school years.</p>
<div class="sr-table-wrap"><table class="sr-table"><thead><tr><th scope="col">Words</th><th scope="col">School score</th><th scope="col">Schools</th></tr></thead><tbody>{wrows}</tbody></table></div>
<p>Reading and math each get their own words from the latest year's Grade 4 and 7 results. "Improving" or "Slipping lately" means the last two years were at least {R.TREND_GAP} points better or worse than the first two of five; we show a trend only when all five years exist. When fewer than {R.LOW_TURNOUT}% of expected students wrote the tests, we add a caution. These cut-offs are our own choice, not the ministry's. The number out of 10 and the rank are still on each school page.</p>
<h2>Each year's rating and the progress label</h2>
<p>The yearly chart on each school page uses the same steps for one year at a time. The "climbing", "steady" or "slipping" label next to the rating comes from the straight-line trend of those yearly ratings: rising by 0.3 points a year or more is climbing, falling by 0.3 points a year or more is slipping, and anything in between is steady. A school needs at least three years of results for a label.</p>
<h2>Small samples and other rules</h2>
<ul class="sp-facts"><li><strong>Small samples:</strong> when fewer than {SP.RULES.SMALL} students were expected to write the tests, one class can move the results a lot. These schools keep their rating, with a note on the card, but are left out of top lists and city ranks.</li>
<li><strong>Schools with secondary grades</strong> are labelled and left out of the elementary top lists.</li>
<li><strong>Online and distributed-learning schools</strong> take students from across B.C., so they are ranked in B.C. only and listed on <a href="/schools/online/">their own page</a>.</li>
<li><strong>Participation:</strong> not every expected student writes the FSA. Each school page shows how many did. When fewer students write, the average says less about the whole school.</li></ul>
<h2>What test scores can't tell you</h2>
<ul class="sp-facts"><li>Whether your child will be happy there, or how welcome families feel.</li><li>How the school supports children with diverse needs or children learning English.</li>
<li>How much of a score comes from the school and how much from families' income and background.</li><li>Anything about arts, music, sport, outdoor learning or kindness.</li>
<li>Results for kindergarten to Grade 3, Grades 5 and 6, or anything beyond reading and math.</li></ul>
<p>Use the rating as one piece, then visit. Our <a href="/schools/guides/how-to-tour-a-school/">school tour checklist</a> can help.</p>
<h2>What's not in the rating yet</h2>
<p>We're checking whether B.C. publishes, school by school, the information needed to compare each school with schools serving similar families, and the Student Learning Survey on whether students feel safe and welcome. We'll only add them if the data is published per school under an open licence.</p>
<h2>Updates</h2>
<p>When the ministry publishes a new year of FSA results, we re-run the data. Ratings, ranks and "updated" dates change; school page addresses stay the same.</p>
<h2>Source and licence</h2>
<p>B.C. Ministry of Education and Child Care, Foundation Skills Assessment (FSA) results and K-12 school lists, from the <a href="https://catalogue.data.gov.bc.ca/" rel="noopener">B.C. Data Catalogue</a>. Contains information licensed under the <a href="https://www2.gov.bc.ca/gov/content/data/policy-standards/open-data/open-government-licence-bc" rel="noopener">Open Government Licence – British Columbia</a>. {SP.EN_CREDIT}This site is not affiliated with the Fraser Institute or the Province of B.C.</p>
<p><a href="/schools/">Search and compare B.C. schools</a> · <a href="/schools/guides/">Guides for parents</a></p>
</div></section>
"""
    return ("How our B.C. school ratings work", "How we rate B.C. elementary schools from FSA test results: the data, the exact formula with a worked example, the small-sample rule and what scores can't tell you.",
            cr_ld, body)


def build(SP, write, head, header, footer, tail):
    """Writes the guide pages and the ratings page. Returns their paths (for the sitemap)."""
    G = guides(SP)
    paths = []
    pages = [("/schools/guides/", guides_index(SP, G)), ("/schools/how-ratings-work/", ratings_page(SP))] + [(f"/schools/guides/{s}/", guide_page(SP, s, g, G)) for s, g in G]
    for path, (t, d, x, b) in pages:
        write(path, head(t, d, path, x) + header("/schools/") + b + tail + footer())
        paths.append(path)
        SP.SCHOOL_MOD[path] = "2026-12-20"
    return paths
