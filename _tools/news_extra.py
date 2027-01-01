"""News section: hub, topic pages, recall tracker, weekend page, key dates and other lasting pages (news Briefs 2 to 4).
Added by Claude on Dec 20, 2026. See CLAUDE-CHANGES.md. build.py calls build(globals()) after the news stories are set up.

Files you can edit without touching code:
  _tools/recalls.json         rows of the recall tracker on /news/recalls/ (add the day a recall is covered)
  _tools/key_dates.json       dates on /news/key-dates/ (past dates drop off by themselves). Rows with "title" and "sub" also show on /news/
  _tools/news_checklist.md    the weekly update checklist
Weekend page: /news/this-weekend-vancouver-kids/ always shows the newest guide_weekend_*.py guide. Keep making the weekly
guide module and news.py entry as before; once its weekend is over, the dated story URL sends readers to the weekend page.
Story fields this file reads (all optional): "ends" (YYYY-MM-DD, shows "This ended on..." after that date and links to
"ended_link"), "author_note" (one line under the byline, Aanchal's words only)."""
import html, json, os, re, sys
import news_hub as _NH   # picture-led hub (Claude, Dec 21, 2026)
import news_weather as _WX   # weather strip on /news/ (Claude, Dec 21, 2026)
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
TOPIC_SLUG = {"Recalls": "recalls", "Money and benefits": "money-and-benefits", "Schools and child care": "schools-and-child-care",
              "Things to do": "things-to-do", "Entertainment": "entertainment", "Health and safety": "health-and-safety", "Work and leave": "work-and-leave"}
# One plain line per topic. Aanchal can replace any of these with her own two lines (TOPIC_INTRO_AANCHAL wins when set).
TOPIC_INTRO = {
    "Recalls": "Product recalls and safety warnings in Canada that matter for families with babies and young kids, newest first.",
    "Money and benefits": "Benefit payment dates, grants, rates and costs that affect B.C. family budgets.",
    "Schools and child care": "School, kindergarten and child care news for B.C. parents, including our school rankings.",
    "Things to do": "Family outings, events and free activities around Metro Vancouver, with dates, prices and links.",
    "Entertainment": "Famous parents on raising their kids, in their own words, and what B.C. families can use from it.",
    "Health and safety": "Health, safety and emergency news for B.C. families, with what to do about it.",
    "Work and leave": "Parental leave, EI and work news for parents in Canada.",
}
TOPIC_INTRO_AANCHAL = {t: "" for t in TOPIC_SLUG}
PER_PAGE = 20
WEEKEND_SLUG = "this-weekend-vancouver-kids"
PATHS, REDIRECTED, MOD = [], set(), {}
TODAY = datetime.now(timezone(timedelta(hours=-7))).date()   # Vancouver date
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def _load(name, default):
    p = os.path.join(HERE, name)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def esc(t):
    return html.escape(t or "")


def anchor(text):
    """Same id rule build.py's render_blocks uses for h2 headings."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("'", "").replace("’", "")).strip("-")[:60]


def nice_date(iso_):
    d = date.fromisoformat(iso_[:10])
    return f"{MONTHS[d.month - 1][:3]} {d.day}, {d.year}"


# ---------- weekend stories ----------
_WK = re.compile(r"things-to-do-in-vancouver-this-weekend-([a-z]+)-(\d{1,2})-(\d{1,2})-(\d{4})")


def weekend_end(n):
    m = _WK.match(n["slug"])
    if not m:
        return None
    mon, d1, d2, y = MONTHS.index(m.group(1).capitalize()) + 1, int(m.group(2)), int(m.group(3)), int(m.group(4))
    end = date(y, mon, d2)
    if d2 < d1:                       # e.g. Dec 31 to Jan 2
        end = date(y + (mon == 12), mon % 12 + 1, d2)
    return end


def weekend_label(n):
    m = _WK.match(n["slug"])
    return f'{m.group(1).capitalize()} {m.group(2)} to {m.group(3)}, {m.group(4)}' if m else ""


def is_redirected(n):
    e = weekend_end(n)
    return bool(e and TODAY > e)


# ---------- small pieces ----------
def c_card(n, B, sub=""):
    """Compact card: square thumbnail on the left, topic label, headline, date."""
    t = B["news_topic"](n)
    img = n.get("image") or ""
    thumb = (f'<img src="{esc(B["card_img"](img))}" alt="" loading="lazy" width="96" height="96">' if img and not img.startswith("ig:") else '<span class="nc-noimg"></span>')
    return (f'<li class="nc"><a href="/news/{n["slug"]}/">{thumb}<span class="nc-txt"><span class="topic-label">{esc(t)}</span>'
            f'<span class="nc-h">{esc(n["title"])}</span><span class="nc-d">{esc(n.get("date_label", ""))}{sub}</span></span></a></li>')


def pager(base, page, pages):
    if pages <= 1:
        return ""
    url = lambda p: ("/" if base == "/news/" else base) if p == 1 else f"{base}page/{p}/"   # page 1 of all news is the home page
    parts = []
    if page > 1:
        parts.append(f'<a rel="prev" href="{url(page - 1)}">Newer stories</a>')
    parts.append(f'<span>Page {page} of {pages}</span>')
    if page < pages:
        parts.append(f'<a rel="next" href="{url(page + 1)}">Older stories</a>')
    return '<nav class="pager" aria-label="More stories">' + " ".join(parts) + "</nav>"


def chips(cur=None):
    return (_NH.ENT_CSS + '<nav class="nchips" aria-label="News topics">' + "".join(
        f'<a href="/news/{s}/"{" aria-current=page" if t == cur else ""}><i class="nh-dot nh-d-{_NH.TOPIC_KEY[t]}" aria-hidden="true"></i>{esc(t)}</a>' for t, s in TOPIC_SLUG.items()) + "</nav>")


def crumb_html(topic=None):
    return ('<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a>'
            + (f' › <a href="/news/{TOPIC_SLUG[topic]}/">{esc(topic)}</a>' if topic in TOPIC_SLUG else "") + "</nav>"
            + (f'<p class="topic-label">{esc(topic)}</p>' if topic else ""))


def crumb_ld(site, items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": nm, "item": site + u} for i, (nm, u) in enumerate(items, 1)]}) + "</script>\n"


def related_html(n, B):
    """'More on {topic}': the 3 newest other stories in the same topic."""
    t = B["news_topic"](n)
    others = [x for x in live_items(B) if x["slug"] != n["slug"] and B["news_topic"](x) == t][:3]
    if not others:
        return ""
    return (f'<section class="news-more"><div class="wrap"><h2>More on {esc(t.lower() if t != "Recalls" else "recalls")}</h2>'
            f'<ul class="nlist">{"".join(c_card(x, B) for x in others)}</ul><p><a href="/news/{TOPIC_SLUG[t]}/">All {"recall" if t == "Recalls" else esc(t.lower())} stories</a></p></div></section>')


def ended_html(n):
    e = n.get("ends")
    if not e or TODAY <= date.fromisoformat(e):
        return ""
    link = n.get("ended_link") or "/"
    return f'<p class="ended">This ended on {nice_date(e)}. <a href="{esc(link)}">See what\'s on now</a>.</p>'


def author_note(n):
    t = (n.get("author_note") or "").strip()
    return f'<p class="author-note">{esc(t)}</p>' if t else ""


def live_items(B):
    return [n for n in B["NEWS_ITEMS"] if not is_redirected(n)]


# ---------- hub ----------
def recall_rows():
    rows = _load("recalls.json", {"rows": []})["rows"]
    cut = TODAY - timedelta(days=365)
    rows = [r for r in rows if date.fromisoformat(r["date"]) >= cut]
    return sorted(rows, key=lambda r: r["date"], reverse=True)


def key_dates():
    d = _load("key_dates.json", {"dates": []})["dates"]
    keep = [x for x in d if date.fromisoformat(x.get("end") or x["date"]) >= TODAY]
    return sorted(keep, key=lambda x: x["date"])


def date_label(x):
    s = nice_date(x["date"])
    if x.get("end") and x["end"] != x["date"]:
        s += f' to {nice_date(x["end"])}'
    return s


def newest_weekend(B):
    w = [n for n in B["NEWS_ITEMS"] if _WK.match(n["slug"])]
    return max(w, key=lambda n: weekend_end(n)) if w else None


def _this_module():
    return sys.modules[__name__]


def hub_pages(B):
    """The home page (news_hub.page_one; it was /news/ until Jan 2027), then every live story it doesn't show on /news/page/2/ and on."""
    items = live_items(B)
    first, shown = _NH.page_one(B, _this_module(), items)
    slugs = {n["slug"] for n in shown}
    rest = [n for n in items if n["slug"] not in slugs]
    pages = 1 + max(1, -(-len(rest) // PER_PAGE))
    for page in range(1, pages + 1):
        if page == 1:
            chunk = shown
            upd = max(((n.get("updated") or n.get("published") or n.get("date") or "")[:10] for n in items), default=None)
            body = (_NH.HUB_CSS + f'<div class="wrap nhub nx"><div class="nx-title"><h1>News for B.C. parents</h1>'
                    f'<div class="nx-line">{f"Updated {_NH.short_date(upd)}. " if upd else ""}{_WX.strip()}</div></div>{first}</div>' + _NH.SCRIPT)
            title, path, tail = "News for B.C. parents | Nurtured by Aanchal", "/", ""
            desc = "Recalls to check, dates to know and things to do with kids in B.C., plus finders for schools, daycares and doctors. Every source linked."
        else:
            chunk = rest[(page - 2) * PER_PAGE: (page - 1) * PER_PAGE]
            g, _ = _NH.grid(B, chunk)
            body = (f'<div class="wrap nhub nh">{crumb_html()}<h1>News for B.C. parents: page {page}</h1>{chips()}'
                    f'<section class="nh-sec"><div class="nh-head"><h2 id="latest">Older stories</h2></div>{g}{pager("/news/", page, pages)}</section></div>' + _NH.SCRIPT)
            title, desc, path, tail = f"News for B.C. parents, page {page}", f"Older news stories for B.C. parents, page {page} of {pages}.", f"/news/page/{page}/", B["NEWS_SIGNUP"]
        ld = (B["SITE_LD"] if page == 1 else crumb_ld(B["SITE"], [("Home", "/"), (f"Older stories, page {page}", path)])) + '<script type="application/ld+json">' + json.dumps(
            {"@context": "https://schema.org", "@type": "CollectionPage", "name": "News for B.C. parents", "url": B["SITE"] + path,
             "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f'{B["SITE"]}/news/{n["slug"]}/'} for i, n in enumerate(chunk, 1)]}}) + "</script>\n"
        yield path, title, desc, ld, f"<section>{body}</section>" + tail


def topic_pages(B):
    items = live_items(B)
    for t, s in TOPIC_SLUG.items():
        lst = [n for n in items if B["news_topic"](n) == t]
        pages = max(1, -(-len(lst) // PER_PAGE))
        for page in range(1, pages + 1):
            chunk = lst[(page - 1) * PER_PAGE: page * PER_PAGE]
            base = f"/news/{s}/"
            path = base if page == 1 else f"{base}page/{page}/"
            lead = chunk[0] if (page == 1 and chunk) else None
            big = ""
            if lead:
                big = (f'<a class="nbig" href="/news/{lead["slug"]}/"><img src="{esc(B["card_img"](lead["image"]))}" alt="{esc(lead.get("image_alt", ""))}" fetchpriority="high">'
                       f'<span class="nc-h">{esc(lead["title"])}</span><span class="nc-d">{esc(lead.get("date_label", ""))} · {esc(lead["summary"])}</span></a>')
                chunk = chunk[1:]
            intro = TOPIC_INTRO_AANCHAL.get(t) or TOPIC_INTRO[t]
            tracker = recall_tracker_html() if (t == "Recalls" and page == 1) else ""
            body = (f'<section><div class="wrap nhub">{crumb_html()}<h1>{esc(t)}{"" if page == 1 else f": page {page}"}</h1><p class="nlead">{esc(intro)}</p>{chips(t)}'
                    f'{tracker}{"<h2>Stories</h2>" if tracker else ""}{big}<ul class="nlist">{"".join(c_card(n, B) for n in chunk)}</ul>{pager(base, page, pages)}</div></section>' + B["NEWS_SIGNUP"])
            ld = crumb_ld(B["SITE"], [("Home", "/"), (t, base)]) + '<script type="application/ld+json">' + json.dumps(
                {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{t}: news for B.C. parents", "url": B["SITE"] + path,
                 "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i, "url": f'{B["SITE"]}/news/{n["slug"]}/'}
                                                                         for i, n in enumerate(([lead] if lead else []) + chunk, 1)]}}) + "</script>\n"
            if t == "Recalls" and page == 1:
                ld += recall_ld(B["SITE"])
            title = f"{t}: news for B.C. parents" + ("" if page == 1 else f", page {page}")
            yield path, title, (f"Recall tracker for Canadian kids' products, plus every recall story." if t == "Recalls" else intro)[:158], ld, body


# ---------- recall tracker ----------
CATS = ["Baby gear", "Toys", "Food", "Car seats and travel", "Clothing", "Other"]


def recall_tracker_html():
    rows = recall_rows()
    if not rows:
        return ""
    tr = "".join(f'<tr data-cat="{esc(r["category"])}"><td>{nice_date(r["date"])}</td><td><a href="{esc(r["link"])}">{esc(r["product"])}</a></td>'
                 f'<td>{esc(r["brand"])}</td><td>{esc(r["reason"])}</td><td>{esc(r["category"])}</td></tr>' for r in rows)
    checked = _load("recalls.json", {}).get("checked", "")
    cats = "".join(f'<button type="button" class="sr-chip" data-cat="{esc(c)}" aria-pressed="false">{esc(c)}</button>' for c in CATS)
    return (f'<section class="rtrack" id="tracker"><h2>Recall tracker</h2>'
            f'<p class="nsub">Last checked {nice_date(checked) if checked else ""}. Health Canada lists every recall; this page lists the ones that matter for kids, from the last 12 months.</p>'
            f'<div class="rt-tools"><label for="rtQ" class="sr-lab">Search recalls</label><input id="rtQ" type="search" placeholder="Product, brand or reason" autocomplete="off">'
            f'<div class="rt-cats">{cats}</div></div>'
            f'<div class="tbl-scroll" role="region" aria-label="Recall tracker" tabindex="0"><table class="glance rt-table"><thead><tr><th scope="col">Date</th><th scope="col">Product</th>'
            f'<th scope="col">Brand</th><th scope="col">Reason</th><th scope="col">Category</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p class="rt-none nsub" hidden>No recalls match. Try another word.</p>'
            '<script>(function(){var q=document.getElementById("rtQ"),rows=[].slice.call(document.querySelectorAll(".rt-table tbody tr")),bs=[].slice.call(document.querySelectorAll(".rt-cats button")),none=document.querySelector(".rt-none");'
            'function run(){var t=q.value.trim().toLowerCase(),on=bs.filter(function(b){return b.getAttribute("aria-pressed")==="true"}).map(function(b){return b.dataset.cat}),n=0;'
            'rows.forEach(function(r){var ok=(!t||r.textContent.toLowerCase().indexOf(t)>=0)&&(!on.length||on.indexOf(r.dataset.cat)>=0);r.hidden=!ok;if(ok)n++;});none.hidden=n>0;}'
            'q.addEventListener("input",run);bs.forEach(function(b){b.addEventListener("click",function(){b.setAttribute("aria-pressed",b.getAttribute("aria-pressed")!=="true");run();});});})();</script></section>')


def recall_ld(site):
    rows = [r for r in recall_rows() if r["link"].startswith("/news/")]
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "ItemList", "name": "Recalls that matter for kids in Canada",
        "itemListElement": [{"@type": "ListItem", "position": i, "name": r["product"], "url": site + r["link"]} for i, r in enumerate(rows, 1)]}) + "</script>\n"


# ---------- weekend page ----------
def weekend_page(B):
    wk = newest_weekend(B)
    if not wk:
        return None
    lab = weekend_label(wk)
    n = dict(wk)
    n["title"] = f"Things to do with kids in Vancouver this weekend: {lab}"
    body = B["guide_html"](n).replace(f'/news/{wk["slug"]}/', f"/news/{WEEKEND_SLUG}/")
    note = ""
    if TODAY > weekend_end(wk):
        note = (f'<p class="ended">This list was for {lab}. The next weekend\'s picks are posted on Thursday.</p>')
    srcs = "".join(f'<li><a href="{esc(u)}" rel="noopener">{esc(l)}</a></li>' for l, u in wk["sources"])
    body = note + body + f'<section><div class="wrap prose"><h2>Sources</h2><ul class="sources">{srcs}</ul></div></section>' + B["NEWS_SIGNUP"]
    upd = wk.get("published") or wk["date"]
    ld = crumb_ld(B["SITE"], [("Home", "/"), ("Things to do", "/news/things-to-do/"), ("This weekend", f"/news/{WEEKEND_SLUG}/")])
    ld += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": n["title"],
        "datePublished": "2026-12-20T06:00:00-07:00", "dateModified": upd if "T" in upd else upd + "T06:00:00-07:00",
        "image": [wk["image"]], "author": B["AUTHOR"], "publisher": B["PUBLISHER"], "mainEntityOfPage": f'{B["SITE"]}/news/{WEEKEND_SLUG}/'}) + "</script>\n"
    ld += f'<meta property="og:image" content="{esc(wk["image"])}">\n'
    title = f"Things to do with kids in Vancouver this weekend"
    desc = f"Things to do in Vancouver this weekend with kids, {lab}: my top 5, free picks and ticketed events, with prices, ages and links."
    return f"/news/{WEEKEND_SLUG}/", title, desc[:158], ld, body


# ---------- key dates ----------
def key_dates_page(B):
    kd = key_dates()
    by = {}
    for x in kd:
        d = date.fromisoformat(x["date"])
        by.setdefault((d.year, d.month), []).append(x)
    secs = ""
    for (y, m), xs in by.items():
        lis = "".join(f'<li><strong>{date_label(x)}:</strong> {esc(x["label"])}'
                      + (f' <a href="{esc(x["link"])}">Our story</a>.' if x.get("link") else "")
                      + f' <span class="nsub">Source: <a href="{esc(x["source_url"])}" rel="noopener">{esc(x["source"])}</a>, checked {esc(x["checked"])}.</span></li>' for x in xs)
        secs += f'<h2>{MONTHS[m - 1]} {y}</h2><ul class="sp-facts">{lis}</ul>'
    body = (f'<section><div class="wrap nhub prose">{crumb_html()}<h1>Key dates for B.C. parents</h1>'
            f'<p class="nlead">Benefit payments, registration deadlines and seasonal dates that B.C. families act on, month by month. Each date links to its source. Past dates drop off by themselves.</p>'
            f'{secs}<p>Kindergarten dates for more districts are in our <a href="/schools/guides/kindergarten-registration-bc/">kindergarten registration guide</a>, and every school is on <a href="/schools/">our school rankings</a>.</p></div></section>'
            + B["NEWS_SIGNUP"])
    ld = crumb_ld(B["SITE"], [("Home", "/"), ("Key dates", "/news/key-dates/")])
    return "/news/key-dates/", "Key dates for B.C. parents", "Canada Child Benefit days, kindergarten registration deadlines and other dates B.C. parents act on, month by month, each with its source.", ld, body


# ---------- CCB payment dates (year-free page) ----------
CCB_2027 = ["2027-01-20", "2027-02-19", "2027-03-19", "2027-04-20", "2027-05-20", "2027-06-18", "2027-07-20", "2027-08-20", "2027-09-20", "2027-10-20", "2027-11-19", "2027-12-13"]
CRA_CAL = "https://www.canada.ca/en/services/benefits/calendar.html"
BCFB = "https://www2.gov.bc.ca/gov/content/family-social-supports/affordability/family-benefit"


def ccb_page(B):
    rows = "".join(f'<tr><td>{MONTHS[date.fromisoformat(d).month - 1]} {date.fromisoformat(d).day}, {d[:4]}</td><td>{date.fromisoformat(d).strftime("%A")}</td>'
                   f'<td>{"Paid" if date.fromisoformat(d) < TODAY else "Coming"}</td></tr>' for d in CCB_2027)
    nxt = next((d for d in CCB_2027 if date.fromisoformat(d) >= TODAY), None)
    nx = f'The next payment is on <strong>{date.fromisoformat(nxt).strftime("%A, %B %-d, %Y")}</strong>.' if nxt else "All 2027 payments have been made."
    body = (f'<section><div class="wrap nhub prose">{crumb_html("Money and benefits")}<h1>Canada Child Benefit payment dates</h1>'
            f'<p class="nsub">Updated December 20, 2026</p>'
            f'<p class="nlead">{nx} The B.C. Family Benefit is paid in the same deposit, so B.C. families see one payment on these dates.</p>'
            f'<h2>2027 payment dates</h2><div class="tbl-scroll" role="region" aria-label="CCB payment dates 2027" tabindex="0"><table class="glance"><thead><tr><th scope="col">Date</th><th scope="col">Day</th><th scope="col">Status</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="nsub">Source: <a href="{CRA_CAL}" rel="noopener">Government of Canada benefits payment calendar</a>, checked December 19, 2026.</p>'
            f'<h2>The B.C. Family Benefit</h2><p>The Province of B.C. pays the <a href="{BCFB}" rel="noopener">B.C. Family Benefit</a> as a combined payment with the Canada Child Benefit, so it arrives on the dates above.</p>'
            f'<h2>Amounts change every July</h2><p>Payments from January to June are based on the tax return two years back, and payments from July on the most recent one, so filing your taxes on time avoids a gap.</p>'
            f'<p>More: <a href="/news/canada-child-benefit-payment-dates-2027-bc/">our story on the 2027 dates and the grocery benefit</a> · <a href="/news/key-dates/">all key dates for B.C. parents</a></p>'
            f'<h2>Sources</h2><ul class="sources"><li><a href="{CRA_CAL}" rel="noopener">Government of Canada: Benefits payment dates calendar</a></li><li><a href="{BCFB}" rel="noopener">Province of B.C.: B.C. Family Benefit</a></li></ul></div></section>'
            + B["NEWS_SIGNUP"])
    ld = crumb_ld(B["SITE"], [("Home", "/"), ("Money and benefits", "/news/money-and-benefits/"), ("CCB payment dates", "/news/canada-child-benefit-payment-dates/")])
    ld += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": "Canada Child Benefit payment dates",
        "datePublished": "2026-12-20T06:00:00-07:00", "dateModified": "2026-12-20T06:00:00-07:00", "author": B["AUTHOR"], "publisher": B["PUBLISHER"],
        "mainEntityOfPage": B["SITE"] + "/news/canada-child-benefit-payment-dates/"}) + "</script>\n"
    return "/news/canada-child-benefit-payment-dates/", "Canada Child Benefit payment dates 2027", "Every Canada Child Benefit payment date for 2027, with the next one first. B.C. Family Benefit comes in the same deposit.", ld, body


# ---------- how we report ----------
def how_we_report(B):
    mail = f'<a href="mailto:{B["EMAIL"]}?subject=Correction">{B["EMAIL"]}</a>'
    body = (f'<section><div class="wrap nhub prose">{crumb_html()}<h1>How we report the news</h1>'
            '<p class="nlead">News on this site is written for B.C. parents: what happened, what it means for families, and what to do about it.</p>'
            '<h2>Where our news comes from</h2>'
            '<ul class="bul"><li><strong>News stories</strong> bring together official notices, public documents and reporting by named news outlets, and say what it means for families here.</li>'
            '<li><strong>Our own reporting</strong> starts from public records, open data or the official pages of the places involved. We read, count or compare them ourselves. The story says what we looked at, and when.</li>'
            '<li><strong>Guides</strong> gather dates, prices and hours from organizers\' and public bodies\' own pages.</li></ul>'
            '<p>Every story lists its sources at the end, with a link to each one, so you can read the original. Recall stories link to the official notice. '
            'Some of our own reports rest on public records alone. When we haven\'t asked the people involved for comment, we aim to say so.</p>'
            '<p>AI tools help us research and write our news stories. Every story lists its sources so you can check it yourself, and Nurtured by Aanchal is responsible for everything we publish.</p>'
            '<h2>Photos</h2><p>Many of our news photos come from Wikimedia Commons, Unsplash, public agencies or event organizers. The credit beside a photo says whose it is. '
            'Some show a similar place or thing, not the exact one in the story. If a photo is yours and shouldn\'t be here, <a href="/terms/#takedown">ask us to take it down</a>.</p>'
            '<h2>Famous parents and their kids</h2><p>In stories about famous parents, we go by what they have said in public. We don\'t use paparazzi photos of children.</p>'
            f'<h2 id="corrections" style="scroll-margin-top:96px">Corrections</h2><p>Seen a mistake? Email {mail} with the link to the page, what\'s wrong and, if you have one, a source that shows the right fact. '
            'We\'ll check it and fix what\'s wrong as soon as we can.</p>'
            '<p>When a fact in a published story changes, we mark the story "Updated" with the date. If we got something important wrong, we say on the page what it was. Small fixes, such as a typo, may not be marked.</p>'
            '<h2>If a story is about you</h2><p>If you think a story about you, your child or your organization is wrong or unfair, or shows something private, write to the same address. '
            'We\'ll look at it again. We may correct it, add your side or take something out.</p>'
            '<h2>What our news isn\'t</h2><p>Nothing in our news is legal, financial or medical advice. Check the original sources and official notices before you act. Our <a href="/terms/">terms of use</a> say more.</p>'
            '<h2>Ads, affiliate links and sponsors</h2><p>News pages load Google\'s ad code only if you accept cookies. When ads show, Google chooses them. Some brand links and codes elsewhere on this site earn a commission, and those are labelled. '
            'Read the full <a href="/disclosure/">disclosure</a>.</p>'
            '<p class="note">Also in the small print: <a href="/terms/">Terms of use</a> · <a href="/privacy/">Privacy policy</a> · <a href="/disclosure/">Disclosure</a></p></div></section>')
    ld = crumb_ld(B["SITE"], [("Home", "/"), ("How we report", "/news/how-we-report/")])
    return "/news/how-we-report/", "How we report the news", "Where the news on Nurtured by Aanchal comes from, how to ask for a correction, and how photos, ads and affiliate links are handled.", ld, body


# ---------- story touch-ups made at build time (so news.py itself stays as Ray and the Content Bot keep it) ----------
def prepare(items):
    for n in items:
        if n["slug"] == "canada-child-benefit-december-11-2026-payment-early":
            n.setdefault("ends", "2026-12-11")
            n.setdefault("ended_link", "/news/canada-child-benefit-payment-dates/")
            if not any("canada-child-benefit-payment-dates/" in str(b[1]) for b in n["blocks"]):
                n["blocks"] = [("p", '<strong>All payment dates:</strong> every 2027 Canada Child Benefit date is on our <a href="/news/canada-child-benefit-payment-dates/">CCB payment dates page</a>.')] + list(n["blocks"])
        if n["slug"] == "canada-child-benefit-payment-dates-2027-bc" and not any("canada-child-benefit-payment-dates/" in str(b[1]) for b in n["blocks"]):
            n["blocks"] = [("p", 'We keep the <a href="/news/canada-child-benefit-payment-dates/">CCB payment dates page</a> up to date, with the next payment first.')] + list(n["blocks"])


# ---------- build ----------
def build(B):
    write, head, header, footer = B["write"], B["head"], B["header"], B["footer"]
    pages = list(hub_pages(B)) + list(topic_pages(B))
    for fn in (weekend_page, key_dates_page, ccb_page, how_we_report):
        r = fn(B)
        if r:
            pages.append(r)
    for path, title, desc, ld, body in pages:
        write(path, head(title, desc, path, ld) + header("/news/") + body + footer())
        if path != "/":
            PATHS.append(path)
        MOD[path] = B["iso"](live_items(B)[0], "updated") if (path.startswith("/news/page/") or path == "/" or any(path.startswith(f"/news/{s}/") for s in TOPIC_SLUG.values())) else "2026-12-20T06:00:00-07:00"
    # /news/ is now the home page. An instant refresh plus the canonical link is the closest thing to a permanent move on GitHub Pages;
    # no "noindex" here, so search engines pass the old address on to "/" instead of just dropping it. Keep this file for good.
    os.makedirs("news", exist_ok=True)
    with open("news/index.html", "w") as f:
        f.write(f'''<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>News for B.C. parents</title>
<link rel="canonical" href="{B["SITE"]}/"><meta http-equiv="refresh" content="0; url=/"><script>location.replace("/"+location.search+location.hash)</script></head>
<body><p>The news is now on our <a href="/">home page</a>.</p></body></html>''')
    for n in B["NEWS_ITEMS"]:
        if is_redirected(n):
            REDIRECTED.add(n["slug"])
            B["redirect"](f'/news/{n["slug"]}/', f"/news/{WEEKEND_SLUG}/", "Things to do with kids in Vancouver this weekend")
    return PATHS
