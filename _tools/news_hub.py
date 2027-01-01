"""The news page, which is the site's home page since Jan 2027 (it was /news/). Claude, Dec 21, 2026, at Anuj's request. See CLAUDE-CHANGES.md.

news_extra.hub_pages() calls page_one() for the home page and grid() for the older pages, /news/page/N/.
It was redesigned on Dec 29, 2026 (approved by Anuj): see page_one() below for what fills each part.
Times show as "3h ago", "Yesterday", "4 days ago", then "Dec 9", worked out in the reader's browser
from each story's publish time, so they stay right between builds. Without JavaScript the date shows.

CARD_PHOTOS: a hub-only photo for a story whose own photo is a building or repeats another story's.
Only freely licensed photos, with credit. Credits for the ones shown are listed at the bottom of /news/.
"""
import html, json, os, re
from datetime import date, timedelta

esc = lambda t: html.escape(t or "")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOPIC_KEY = {"Recalls": "rec", "Money and benefits": "mon", "Schools and child care": "sch",
             "Things to do": "out", "Entertainment": "ent", "Health and safety": "hea", "Work and leave": "wor"}
# Entertainment's colour (Jan 1, 2027). It travels with the topic buttons, which every page that shows a topic colour has,
# because a change to site.css would give all 1,800 pages a new stylesheet address. Seven buttons don't fit one line on a computer, so there they wrap.
ENT_CSS = "<style>.nh-d-ent{background:#C0507A}.nh-bg-ent{background:#8F3A5A}@media (min-width:860px){.nhub .nchips{flex-wrap:wrap;overflow:visible}}</style>"
SHORT = {"Money and benefits": "Money", "Schools and child care": "Schools", "Health and safety": "Health"}

C = "https://commons.wikimedia.org/wiki/Special:FilePath/"
CARD_PHOTOS = {
    "translink-holiday-service-christmas-new-years-eve-2026": (
        "/images/news/holiday-train-illustration.jpg",
        "Illustration of a train crossing a snowy scene with mountains and evergreens",
        "Holiday train illustration by Nurtured by Aanchal"),
    "bank-of-canada-rate-hike-december-2026-bc-families": (
        C + "Toddler_in_festive_sweater_engages_with_family_while_exploring_a_storybook_during_a_cozy_indoor_gathering.jpg?width=960",
        "A toddler in a festive sweater looking at a storybook with family at home",
        "Shixart1985, CC BY 2.0, via Wikimedia Commons"),
    "bc-sex-ed-two-weeks-notice-parents-january-2027": (
        C + "A_single_mother_reading_a_book_to_her_two_children_(P055043-925678).jpg?width=960",
        "A mother reading a book with her two children on a sofa",
        "Oscar del Pozo / European Commission, CC BY 4.0, via Wikimedia Commons"),
    "icbc-basic-rates-frozen-until-2028-bc-families": (
        C + "Infant_securely_fastened_in_car_seat_during_family_outing_in_a_cozy_winter_outfit.jpg?width=960",
        "A baby in a winter outfit buckled into a car seat",
        "Shixart1985, CC BY 2.0, via Wikimedia Commons"),
    "kindergarten-registration-2027-bc-dates-by-school-district": (
        C + "Children_engage_in_creative_play_with_colorful_materials_in_a_vibrant_learning_environment.jpg?width=960",
        "Young children playing with modelling clay at small classroom tables",
        "Shixart1985, CC BY 2.0, via Wikimedia Commons"),
    "west-heights-elementary-mission-kindergarten-students-walked-home-unnoticed": (
        C + "Big_brother_holding_little_brother%27s_hand_walking_home_from_school,_Shiraz,_Iran_(15515926721).jpg?width=960",
        "Two young brothers with backpacks walking home from school, holding hands",
        "Julia Maudlin, CC BY 2.0, via Wikimedia Commons"),
    "canada-child-benefit-payment-dates-2027-bc": (
        C + "Mother_and_daughter_standing_near_window_at_Christmas_time._(51749209306).jpg?width=960",
        "A mother and her young daughter by a window at Christmas time",
        "Nenad Stojkovic, CC BY 2.0, via Wikimedia Commons"),
    "kindergarten-registration-2027-metro-vancouver-dates-by-district": (
        C + "Child_and_adult_play_with_picture_cards_on_a_classroom_rug.jpg?width=960",
        "A young child and an adult playing with picture cards on a classroom rug",
        "Shixart1985, CC BY 2.0, via Wikimedia Commons"),
}
# Stories filed under Things to do that aren't outings (kept off the weekend row)
WEEKEND_SKIP = {"washington-permanent-standard-time-bill-bc-hour-ahead",
                # Christmas headlines: old news once Christmas is over, though the hours inside run to Jan 3
                "pools-rinks-open-christmas-new-years-metro-vancouver-2026", "library-holiday-hours-metro-vancouver-christmas-2026"}

ICONS = {  # 24px stroke icons, by the first word of a This week line
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "note": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
    "book": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M8 3v4M16 3v4M4 10h16M12 13v5M9.5 15.5h5"/>',
    "apply": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
    "go": '<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
}


def icon(word):
    p = ICONS.get(word.lower().strip(":,"), ICONS["check"])
    return f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'


def short_date(iso_):
    d = date.fromisoformat(iso_[:10])
    return f'{["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][d.month - 1]} {d.day}'


def when(B, n):
    iso_ = B["iso"](n)
    return f'<time datetime="{esc(iso_)}" data-rel>{short_date(iso_)}</time>'


class Page:
    """Tracks photos already shown, so none repeats."""
    def __init__(self, B):
        self.B, self.used, self.credits = B, set(), []

    def photo(self, n, allow_alt=True):
        img = n.get("image") or ""
        key = img.split("?")[0]
        if img and not img.startswith("ig:") and key not in self.used and not (allow_alt and n["slug"] in CARD_PHOTOS and CARD_PHOTOS[n["slug"]]):
            self.used.add(key)
            return self.B["card_img"](img), n.get("image_alt", "")
        alt = CARD_PHOTOS.get(n["slug"]) if allow_alt else None
        if alt and alt[0].split("?")[0] not in self.used:
            self.used.add(alt[0].split("?")[0])
            self.credits.append(alt[2])
            return self.B["card_img"](alt[0]), alt[1]
        return None, None

    def topic(self, n):
        t = self.B["news_topic"](n)
        return t, TOPIC_KEY.get(t, "hea")


def card(P, n, size="m", lazy=True):
    """Photo card. size: 'xl' lead, 'l' side tile, 'm' grid card."""
    t, k = P.topic(n)
    src, alt = P.photo(n)
    load = 'loading="lazy"' if lazy else 'fetchpriority="high"'
    label = f'<span class="nh-tag nh-t-{k}">{esc(SHORT.get(t, t))}</span>'
    if size in ("xl", "l"):
        media = (f'<img src="{esc(src)}" alt="{esc(alt)}" {load}>' if src else f'<span class="nh-tile nh-bg-{k}"></span>')
        sub = f'<span class="nh-sum">{esc(n.get("summary", ""))}</span>' if size == "xl" else ""
        return (f'<a class="nh-over nh-{size}" href="/news/{n["slug"]}/">{media}<span class="nh-shade"></span>'
                f'<span class="nh-cap"><span class="nh-meta">{label}{when(P.B, n)}</span><span class="nh-h">{esc(n["title"])}</span>{sub}</span></a>')
    if src:
        media = f'<span class="nh-img"><img src="{esc(src)}" alt="{esc(alt)}" {load}></span>'
    else:
        media = f'<span class="nh-img nh-tile nh-bg-{k}"><span>{esc(t)}</span></span>'
    return (f'<li><a class="nh-card" href="/news/{n["slug"]}/">{media}'
            f'<span class="nh-meta"><i class="nh-dot nh-d-{k}"></i><b>{esc(SHORT.get(t, t))}</b> · {when(P.B, n)}</span>'
            f'<span class="nh-h">{esc(n["title"])}</span></a></li>')


def grid(B, chunk, P=None):
    P = P or Page(B)
    return f'<ul class="nh-grid">{"".join(card(P, n) for n in chunk)}</ul>', P


def hub_img(n):
    """Our own small copy of a story photo (images/hub/<slug>.jpg, made by hub_thumbs.py), else the photo where it lives."""
    if n.get("thumb"):
        return n["thumb"]
    p = f"/images/hub/{n['slug']}.jpg"
    if os.path.exists(os.path.join(ROOT, p.lstrip("/"))):
        return p
    return (n.get("image") or "").replace("?width=1200", "?width=640").replace("?width=1600", "?width=640").replace("w=1200", "w=640")


def credit_text(n):
    c = html.unescape(re.sub(r"<[^>]+>", "", n.get("credit") or ""))
    c = re.sub(r"^(Photo|Illustration|Map|Chart|Calendar):\s*", "", c).split(", from ")[0]
    return re.sub(r"\s*\(.*?\)\s*$", "", c.split(", via Wikimedia")[0]).strip().rstrip(".")


def ends_attr(iso_):
    return f' data-ends="{esc(iso_)}"' if iso_ else ""


def pick_lead(B, items, today, over):
    """The top story: from today, else from yesterday (Vancouver), else none. Nothing can be pinned.
    Anuj, Dec 30, 2026: "Dont show stale content on top. Msn or yahoo will never do that".
    Within the day: the story marked "top_story": True, else the newest one with a "fact" that isn't an outing or a celebrity story, else the newest."""
    for day in (today, today - timedelta(days=1)):
        fresh = [n for n in items if B["iso"](n)[:10] == str(day) and not over(n)]
        if fresh:
            return (next((n for n in fresh if n.get("top_story")), None)
                    or next((n for n in fresh if n.get("fact") and B["news_topic"](n) not in ("Things to do", "Entertainment")), None) or fresh[0])
    return None


# The home page is a plain file, so on a quiet day nobody rebuilds it. This runs in the reader's browser, before the page is drawn:
# once the top story is older than yesterday (or its own end date has passed), it moves down into Latest and Dates to know goes on top.
LEAD_GUARD = """<script data-lead-guard>
(function(){var s=document.currentScript,r=s.closest('.nx-flow'),a=r.querySelector('.nx-lead'),t=a.querySelector('time').getAttribute('datetime');
function day(d){return new Intl.DateTimeFormat('en-CA',{timeZone:'America/Vancouver',year:'numeric',month:'2-digit',day:'2-digit'}).format(d);}
var now=day(new Date()),e=a.getAttribute('data-until');
if((Date.parse(now)-Date.parse(day(new Date(t))))/864e5>1||(e&&now>e))r.classList.add('nx-old');})();
</script>"""


def find_row(B):
    """The four finder tools, below Latest: right under it on a phone, under the Latest and Things to do columns on a computer.
    The page opens on the top story (Anuj, Jan 1, 2027: "why do we need this on top")."""
    short = {"/schools/": "Schools", "/schools/kindergarten-registration/": "Kindergarten", "/childcare/": "Daycares", "/doctors/": "Doctors"}
    return ('<nav class="nx-find" aria-label="Find near home">' + "".join(
        f'<a href="{h}"><svg class="nav-ico" viewBox="0 0 24 24" aria-hidden="true">{B["_FIND_ICONS"].get(i, "")}</svg><span><b>{esc(short.get(h, t))}</b><small>{esc(d)}</small></span></a>'
        for t, h, d, i in B["FIND"]) + "</nav>")


def page_one(B, NX, items):
    """The news part of the home page (Dec 29, 2026 redesign). Every story shows once. Returns (html, stories shown).

    lead     pick_lead(): a story from today or yesterday, or no lead at all. Optional story fields: "fact": (big number, line under it) and "deck".
    dates    key_dates.json rows that have a "title" (and "sub"); soonest five
    recalls  the four newest rows of recalls.json, words only
    latest   everything else published today, newest first (recalls, outings and today's recipes too), then the newest older stories
             that are not recalls, outings or over, to at least five rows. "thumb": "" hides a story's picture here.
             On a phone this list comes straight after the lead (Anuj, Dec 30: "today's headlines should show up here")
    outings  the weekend guide while it's current, then Things to do stories, the ones ending soonest first
    Anything with an end date also leaves by itself in the reader's browser."""
    today = NX.TODAY
    by_slug = {n["slug"]: n for n in B["NEWS_ITEMS"]}
    over = lambda n: bool(n.get("ends")) and date.fromisoformat(n["ends"]) < today
    lead = pick_lead(B, items, today, over)
    shown, used = [lead] if lead else [], []
    href = lambda n: f'/news/{n["slug"]}/'
    label = lambda n: SHORT.get(B["news_topic"](n), B["news_topic"](n))

    todays = [n for n in items if B["iso"](n)[:10] == str(today) and n is not lead and not over(n) and not NX._WK.match(n["slug"])]
    recipes = [r for r in (B.get("RECIPES") or []) if B["iso"](r)[:10] == str(today)]

    def late_li(n, cls=""):
        if n in recipes:
            used.append(n)
            return (f'<li><a href="/recipes/{n["slug"]}/"><span class="nx-st"><span class="nx-k">Recipe, {when(B, n)}</span><b>{esc(n["title"])}</b></span>'
                    f'<img src="{esc(hub_img(n))}" alt="" loading="lazy" width="112" height="84"></a></li>')
        src = n["thumb"] if "thumb" in n else (hub_img(n) if n["slug"] not in CARD_PHOTOS else "")
        if src and n not in used:
            used.append(n)
        img = f'<img src="{esc(src)}" alt="{esc(n.get("image_alt", ""))}" loading="lazy" width="112" height="84">' if src else ""
        return (f'<li{cls}{ends_attr(n.get("ends"))}><a href="{href(n)}"><span class="nx-st"><span class="nx-k">{esc(label(n))}, {when(B, n)}</span><b>{esc(n["title"])}</b></span>{img}</a></li>')

    # lead
    if lead:
        kick = f'<span class="nx-k">{esc(label(lead))}, {when(B, lead)}</span>'
        deck = esc(lead.get("deck") or lead["summary"])
    if not lead:
        pass
    elif lead.get("fact"):
        big, small = lead["fact"]
        inner = (f'{kick}<span><span class="nx-fact">{esc(big)}</span><span class="nx-factline">{esc(small)}</span></span>'
                 f'<span><span class="nx-lh">{esc(lead["title"])}</span><span class="nx-deck">{deck}</span></span>')
        cls = "nx-lead"
    else:
        pic = ""
        if lead.get("image") and lead.get("thumb") != "":
            used.append(lead)
            pic = f'<img src="{esc(hub_img(lead))}" alt="{esc(lead.get("image_alt", ""))}" fetchpriority="high">'
        inner = f'{pic}<span class="nx-leadtxt">{kick}<span class="nx-lh">{esc(lead["title"])}</span><span class="nx-deck">{deck}</span></span>'
        cls = "nx-lead nx-lead-pic"
    until = f' data-until="{esc(lead["ends"])}"' if lead and lead.get("ends") else ""
    lead_html = f'<a class="{cls}" href="{href(lead)}"{until}>{inner}</a>{LEAD_GUARD}' if lead else ""

    # dates
    # Each title once (only the next Canada Child Benefit day). Rows marked "local" (one city or district) only fill empty spots.
    rows, have = [], set()
    for x in NX.key_dates():
        if x.get("title") and x["date"] >= str(today) and x["title"] not in have:
            have.add(x["title"])
            rows.append(x)
    main = [x for x in rows if not x.get("local")]
    kd = sorted(main[:5] + [x for x in rows if x.get("local")][:max(0, 5 - len(main))], key=lambda x: x["date"])
    lis = "".join(
        f'<li{ends_attr(x["date"])}><a href="{esc(x.get("link") or "/news/key-dates/")}"><span class="nx-cal"><small>{short_date(x["date"])[:3]}</small> {date.fromisoformat(x["date"]).day}</span>'
        f'<span class="nx-dt"><b>{esc(x["title"])}</b><span>{esc(x.get("sub", ""))}</span></span></a></li>' for x in kd)
    dates = (f'<section class="nx-dates" aria-labelledby="nx-d"><h2 id="nx-d">Dates to know</h2><ul>{lis}</ul><a class="nx-more" href="/news/key-dates/">All key dates</a></section>') if lis else ""

    # recalls
    rec, seen = [], set()
    for r in NX.recall_rows():
        slug = r["link"].strip("/").split("#")[0].strip("/").split("/")[-1]
        if (lead and slug == lead["slug"]) or slug in seen:
            continue
        seen.add(slug)
        if slug in by_slug and by_slug[slug] not in shown:
            shown.append(by_slug[slug])
        rec.append(f'<li><a href="{esc(r["link"])}"><b>{esc(r["product"])}</b><span>{esc(r["brand"])}. {esc(r["reason"])}</span></a></li>')
        if len(rec) == 4:
            break
    recalls = (f'<section class="nx-rec" aria-labelledby="nx-r"><div class="nx-head"><h2 id="nx-r">Do you have any of these at home?</h2>'
               f'<a href="/news/recalls/">All recalls</a></div><ul>{"".join(rec)}</ul></section>') if rec else ""

    # things to do
    outs = []
    wk = NX.newest_weekend(B)
    if wk and wk is not lead and not NX.is_redirected(wk):
        outs.append((wk, f"/news/{NX.WEEKEND_SLUG}/", f'Things to do in Vancouver this weekend, {NX.weekend_label(wk).rsplit(",", 1)[0]}', NX.weekend_end(wk).isoformat()))
    cand = [n for n in items if n not in shown and n not in todays and B["news_topic"](n) == "Things to do" and not NX._WK.match(n["slug"])
            and n["slug"] not in WEEKEND_SKIP and not over(n) and n.get("image")]
    soonest = sorted([n for n in cand if n.get("ends")], key=lambda n: n["ends"])
    outs += [(n, href(n), n["title"], n.get("ends")) for n in soonest + [n for n in cand if not n.get("ends")]]
    outs = outs[:6]
    shown += [o[0] for o in outs[:3]]
    used += [o[0] for o in outs]
    olis = "".join(f'<li{ends_attr(e)}><a href="{esc(u)}"><img src="{esc(hub_img(n))}" alt="{esc(n.get("image_alt", ""))}" loading="lazy" width="640" height="427"><b>{esc(t)}</b></a></li>' for n, u, t, e in outs)
    things = (f'<section class="nx-out" aria-labelledby="nx-o"><h2 id="nx-o">Things to do with kids</h2><ul>{olis}</ul>'
              f'<a class="nx-more" href="/news/things-to-do/">All things to do</a></section>') if outs else ""

    # latest
    older = [n for n in items if n not in shown and n not in todays and n not in [o[0] for o in outs] and not over(n)
            and B["news_topic"](n) != "Recalls" and not NX._WK.match(n["slug"])]
    late = sorted(todays + recipes, key=B["iso"], reverse=True)[:12]
    late += older[:max(0, 5 - len(late))]
    shown += [n for n in late if n not in recipes and n not in shown]
    # the lead's place in Latest, hidden until LEAD_GUARD takes it off the top
    llis = (late_li(lead, ' class="nx-was"') if lead else "") + "".join(late_li(n) for n in late)
    latest = (f'<section class="nx-late" aria-labelledby="latest"><h2 id="latest">Latest</h2>{NX.chips()}<ul>{llis}</ul>'
              f'<a class="nx-older" href="/news/page/2/">Older stories</a></section>')

    picks = (B.get("PICKS") or [])[:2]
    pk = (f'<p class="nx-picks"><b>Product picks:</b> ' + ", ".join(f'<a href="/news/{p["slug"]}/">{esc(p["title"])}</a>' for p in picks)
          + ". Has Amazon affiliate links.</p>") if picks else ""
    cr = list(dict.fromkeys(c for c in (credit_text(n) for n in used) if c))
    creds = f'<p class="nx-cred">Pictures: {esc("; ".join(cr))}. Resized.</p>' if cr else ""
    mail = (f'mailto:{B["EMAIL"]}?subject=Subscribe%20to%20the%20Sunday%20brief&amp;body=Hi%20Aanchal%2C%20please%20add%20me%20to%20the%20Sunday%20brief.')
    brief = (f'<section class="nx-brief" id="newsletter"><div><h2>The Sunday brief</h2><p>Recalls, dates and weekend plans. One email a week.</p></div>'
             f'<div><a href="{mail}">Get the Sunday brief</a><p>This opens an email to me. Press send and you\'re on the list.</p></div></section>')
    me = ('<section class="nx-me" aria-label="Who makes this site"><img src="/images/aanchal-hero-600.webp" alt="Aanchal Bathija" loading="lazy" width="88" height="88">'
          '<p>I\'m Aanchal: a working mom in Vancouver, raising a toddler.<br><a href="/about/">Read my story</a> <a href="/work-with-me/">Work with me</a></p></section>')
    return (f'<div class="nx-flow{"" if lead else " nx-old"}"><div class="nx-top">{lead_html}{dates}</div>{recalls}<div class="nx-two">{latest}{things}</div>{find_row(B)}</div>{pk}{me}{brief}{creds}'), shown


HUB_CSS = """<style>
.nx{--nxr:#8A2B1D;--pine:#1F4D3A;--line:#E3E5DC}
.nx h1{font-size:1rem;line-height:1.6;letter-spacing:-.01em;font-weight:600;margin:0}
.nx h2{font-size:1.38rem;line-height:1.15;letter-spacing:-.03em;font-weight:700;margin:0}
.nx section{padding:0;margin:0}.nx ul{list-style:none;margin:0;padding:0}.nx li{margin:0}
.nx a:focus-visible{outline:3px solid var(--pine);outline-offset:3px}
.nx-title{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:0 24px;margin:0 0 12px}
.nx-line{font-size:.92rem;line-height:1.6;color:var(--muted);min-height:1.6em}
.nx-line .wx{display:inline}.nx-line .wx[hidden]{display:none}.nx-line .wx.wx-busy{opacity:.55}
.nx-line a{color:var(--muted)}.nx-line .wx-alert{display:inline;padding:0;margin:0;background:none;color:var(--nxr);font-weight:600}
.nx-line select{font:inherit;font-weight:500;color:var(--ink);border:0;border-bottom:1.5px solid var(--slate);background:transparent;padding:2px 0;cursor:pointer;max-width:7.6em}
.nx-find{display:flex;justify-content:space-between;gap:6px}
.nx-find a{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:64px;padding:4px 0;text-decoration:none;color:var(--ink);text-align:center}
.nx-find .nav-ico{flex:0 0 46px;width:46px;height:46px;padding:10px;border-radius:14px}
.nx-find b{display:block;font-weight:600;font-size:.84rem;line-height:1.25;letter-spacing:-.01em}.nx-find small{display:none}
.nx-find a:hover b{text-decoration:underline}
.nx-me{display:flex;align-items:center;gap:18px;margin-top:36px!important}.nx-me img{flex:none;width:88px;height:88px;border-radius:50%;object-fit:cover;object-position:50% 12%}
.nx-me p{margin:0;line-height:1.5}.nx-me a{display:inline-flex;align-items:center;min-height:44px;margin-right:8px;font-weight:600;font-size:.88rem;color:var(--pine)}
.nx-top,.nx-two{display:grid;grid-template-columns:minmax(0,1fr);gap:28px 40px}
.nx-lead{box-sizing:border-box;background:var(--lime);border-radius:24px;padding:clamp(22px,3vw,40px);color:var(--ink);text-decoration:none;display:flex;flex-direction:column;justify-content:space-between;gap:26px}
.nx-lead>span,.nx-lead .nx-fact,.nx-lead .nx-factline,.nx-lh,.nx-deck{display:block}
.nx-k{display:block;font-size:.86rem;font-weight:500;color:var(--olive-dark)}.nx-lead .nx-k{font-weight:600;color:var(--pine)}
.nx-fact{font-size:clamp(3.9rem,9.4vw,8rem);line-height:.92;letter-spacing:-.06em;font-weight:700}
.nx-factline{margin-top:10px;color:#3F3F3F}
.nx-lh{font-size:clamp(1.5rem,2.6vw,2.1rem);line-height:1.13;letter-spacing:-.03em;font-weight:700}
.nx-deck{margin-top:10px;line-height:1.45}.nx-lead:hover .nx-lh{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.nx-lead-pic{padding:0;overflow:hidden;gap:0;justify-content:flex-start}.nx-lead-pic img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.nx-leadtxt{padding:clamp(20px,2.4vw,32px)}.nx-leadtxt .nx-lh{margin-top:6px}
.nx-dates li a{display:flex;align-items:center;gap:16px;min-height:66px;box-sizing:border-box;padding:8px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}
.nx-cal{flex:0 0 54px;font-size:1.75rem;line-height:1.05;font-weight:700;letter-spacing:-.04em}.nx-cal small{display:block;font-size:.8rem;font-weight:500;letter-spacing:0;color:var(--olive-dark)}
.nx-dt{min-width:0;line-height:1.3}.nx-dt b,.nx-dt span{display:block}.nx-dt b{font-weight:600}.nx-dt span{font-size:.86rem;color:var(--muted);margin-top:2px}
.nx li a:hover b{text-decoration:underline}
.nx-more{display:inline-flex;align-items:center;min-height:48px;font-weight:600;font-size:.94rem;color:var(--pine)}
.nx-was,.nx-old .nx-lead{display:none}.nx-old .nx-was{display:list-item}
.nx-old .nx-dates{background:var(--lime);border-radius:24px;padding:clamp(20px,2.4vw,32px)}
.nx section.nx-rec{background:var(--nxr);color:#fff;border-radius:24px;padding:clamp(20px,2.4vw,32px);margin-top:28px}
.nx-head{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:10px}.nx-head a{flex:none;color:#fff;font-weight:600;font-size:.94rem;padding:10px 0}
.nx-rec ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:0 28px}
.nx-rec li a{display:block;height:100%;box-sizing:border-box;border-top:1px solid #B9675A;padding:12px 0;color:#fff;text-decoration:none;line-height:1.35}
.nx-rec li b,.nx-rec li span{display:block}.nx-rec li b{font-weight:600}.nx-rec li span{font-size:.86rem;margin-top:4px;color:#FBE3DE}
.nx-two{margin-top:40px}
.nx .nchips{flex-wrap:wrap;overflow:visible;margin:12px 0 4px}.nx .nchips a{min-height:44px;box-sizing:border-box;font-weight:500;color:var(--ink)}
.nx-late li a{display:flex;gap:18px;align-items:center;padding:15px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}
.nx-st{flex:1;min-width:0}.nx-st b{display:block;margin-top:3px;font-size:1.1rem;line-height:1.28;font-weight:600;letter-spacing:-.015em}
.nx-late li img{flex:none;width:112px;height:84px;object-fit:cover;border-radius:12px}
.nx-older{display:flex;align-items:center;justify-content:center;min-height:52px;margin-top:20px;border:2px solid var(--pine);border-radius:14px;color:var(--pine);font-weight:600;text-decoration:none}.nx-older:hover{background:var(--pine);color:#fff}
.nx-out li:nth-child(n+4){display:none}.nx-out ul{margin-top:14px}
.nx-out li a{display:flex;gap:14px;align-items:center;text-decoration:none;color:var(--ink);padding:16px 0;border-bottom:1px solid var(--line)}
.nx-out li b{font-weight:600;line-height:1.3}.nx-out li img{flex:none;width:96px;height:72px;object-fit:cover;border-radius:12px}
.nx-out li:first-child a{display:block;padding-top:0}.nx-out li:first-child img{width:100%;height:auto;aspect-ratio:3/2;border-radius:18px;display:block}
.nx-out li:first-child b{display:block;margin-top:12px;font-size:1.1rem}
.nx-picks{margin:32px 0 0;font-size:.94rem}
.nx section.nx-brief{background:var(--pine);color:#fff;border-radius:24px;padding:clamp(24px,3vw,40px);margin:36px 0 0;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 48px}
.nx-brief h2{font-size:clamp(1.5rem,2.6vw,2rem);color:#fff}.nx-brief p{margin:8px 0 0;color:var(--lime)}
.nx-brief a{display:inline-flex;align-items:center;min-height:52px;padding:0 24px;border-radius:14px;background:var(--lime);color:var(--ink);font-weight:600;text-decoration:none}.nx-brief a+p{font-size:.86rem}
.nx-cred{font-size:.78rem;line-height:1.5;color:#5A5A5A;margin:20px 0 0}
@media (max-width:859px){.nx-flow{display:flex;flex-direction:column;gap:32px}.nx-top,.nx-two{display:contents}.nx section.nx-rec{margin:0}
.nx-lead,.nx-late,.nx-find{order:-1}.nx-old .nx-late,.nx-old .nx-find{order:0}.nx-old .nx-out{order:1}.nx-late{display:flex;flex-direction:column}.nx-late .nchips{order:1;margin:20px 0 0}.nx-older{order:2}}
@media (min-width:860px){.nx-find{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin:44px 0 0}
.nx-find a{flex-direction:row;text-align:left;gap:14px}.nx-find b{font-size:1rem}.nx-find small{display:block;font-size:.8rem;line-height:1.35;color:var(--muted);margin-top:1px}
.nx-top{grid-template-columns:minmax(0,1.45fr) minmax(0,1fr)}.nx-two{grid-template-columns:minmax(0,1.45fr) minmax(0,1fr)}
.nx-old .nx-top{grid-template-columns:minmax(0,1fr)}.nx-old .nx-dates ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:0 40px}}
</style>"""


SCRIPT = """<script>
(function(){
var tz='America/Vancouver',M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function ymd(d){var p=new Intl.DateTimeFormat('en-CA',{timeZone:tz,year:'numeric',month:'2-digit',day:'2-digit'}).format(d).split('-');return Date.UTC(+p[0],+p[1]-1,+p[2]);}
var now=new Date(),today=ymd(now);
document.querySelectorAll('time[data-rel]').forEach(function(el){
  var t=new Date(el.getAttribute('datetime'));if(isNaN(t))return;
  var mins=Math.floor((now-t)/60000),days=Math.round((today-ymd(t))/864e5),s;
  if(mins<0){return;}
  else if(mins<60){s=Math.max(1,mins)+' min ago';}
  else if(days===0){s=Math.floor(mins/60)+'h ago';}
  else if(days===1){s='Yesterday';}
  else if(days<7){s=days+' days ago';}
  else{var p=new Intl.DateTimeFormat('en-CA',{timeZone:tz,year:'numeric',month:'numeric',day:'numeric'}).formatToParts(t),y,m,d;
    p.forEach(function(x){if(x.type=='year')y=+x.value;if(x.type=='month')m=+x.value;if(x.type=='day')d=+x.value;});
    s=M[m-1]+' '+d+(y!==new Date(today).getUTCFullYear()?', '+y:'');}
  el.textContent=s;
});
document.querySelectorAll('[data-ends]').forEach(function(el){var e=el.getAttribute('data-ends').split('-');if(today>Date.UTC(+e[0],+e[1]-1,+e[2]))el.remove();});
})();
</script>"""
