"""Picture-led /news/ hub (Claude, Dec 21, 2026, at Anuj's request). See CLAUDE-CHANGES.md.

news_extra.hub_pages() calls page_one() for /news/ and grid() for /news/page/N/.
What fills it, all from existing data:
  top        the newest story (always), plus the 2 newest
             Recalls / Health and safety stories
  This week  news_this_week.json lines, shown with an icon by their first word (Check, Note, Book, Apply...)
  Latest     the rest of the stories as photo cards; a photo already used higher on the page is never
             repeated: the card uses CARD_PHOTOS below if it has one, else a coloured headline tile
  Coming up  key_dates.json; next Canada Child Benefit date (picked in the reader's browser too)
  Recalls    recalls.json rows whose story isn't already in the top
  Weekend    the newest weekend guide (hidden once its weekend is over) and other Things to do stories
Times show as "3h ago", "Yesterday", "4 days ago", then "Dec 9", worked out in the reader's browser
from each story's publish time, so they stay right between builds. Without JavaScript the date shows.

CARD_PHOTOS: a hub-only photo for a story whose own photo is a building or repeats another story's.
Only freely licensed photos, with credit. Credits for the ones shown are listed at the bottom of /news/.
"""
import html, json
from datetime import date

esc = lambda t: html.escape(t or "")

TOPIC_KEY = {"Recalls": "rec", "Money and benefits": "mon", "Schools and child care": "sch",
             "Things to do": "out", "Health and safety": "hea", "Work and leave": "wor"}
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
WEEKEND_SKIP = {"washington-permanent-standard-time-bill-bc-hour-ahead"}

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


def page_one(B, NX, items, pager_html):
    P = Page(B)
    by_slug = {n["slug"]: n for n in B["NEWS_ITEMS"]}
    wk_data = NX._load("news_this_week.json", {"lines": []})
    # The lead is always the newest story (Anuj, Dec 22, 2026: "Headlines are 3 days old"). A "lead" pin in
    # news_this_week.json is no longer used for the hub.
    # One exception (Dec 23, 2026, Anuj: "Get it on top"): a story can lead on named dates only, with
    # "lead_on": ["YYYY-MM-DD", ...]. It drops back by itself on the first build after those dates.
    lead = next((n for n in items if str(NX.TODAY) in n.get("lead_on", [])), items[0])
    side = [n for n in items if n is not lead and B["news_topic"](n) in ("Recalls", "Health and safety") and n.get("image")][:2]
    top_slugs = {lead["slug"]} | {n["slug"] for n in side}

    top = (f'<section class="nh-top" aria-label="Top stories">{card(P, lead, "xl", lazy=False)}'
           f'<div class="nh-side">{"".join(card(P, n, "l") for n in side)}</div></section>')

    lines = wk_data.get("lines", [])[:5]
    week = ""
    if lines:
        lis = "".join(f'<li><a href="{esc(l["href"])}"><span class="nh-ic">{icon(l["text"].split()[0])}</span><span>{esc(l["text"])}</span></a></li>' for l in lines)
        upd = f'<span class="nsub">Updated {NX.nice_date(wk_data["updated"])}</span>' if wk_data.get("updated") else ""
        week = f'<section class="nh-week" aria-labelledby="nh-week-h"><div class="nh-head"><h2 id="nh-week-h">This week</h2>{upd}</div><ul>{lis}</ul></section>'

    kd = NX.key_dates()[:3]
    nxt = next((d for d in NX.CCB_2027 if date.fromisoformat(d) >= NX.TODAY), None)
    dates = "".join(
        f'<li><span class="nh-cal"><small>{short_date(x["date"])[:3].upper()}</small>{date.fromisoformat(x["date"]).day}</span>'
        f'<span>{esc(x["label"])}</span></li>' for x in kd)
    ccb = ""
    if nxt:
        d = date.fromisoformat(nxt)
        ccb = (f'<a class="nh-ccb" href="/news/canada-child-benefit-payment-dates/" data-ccb=\'{json.dumps(NX.CCB_2027)}\'>'
               f'<span class="nh-ccb-k">Next Canada Child Benefit</span><span class="nh-ccb-d"><b>{short_date(nxt)}</b> <span>{d.strftime("%A")}</span></span>'
               f'<span class="nh-ccb-s">Every 2027 payment date, plus the B.C. Family Benefit</span></a>')
    soon = (f'<section class="nh-soon" aria-label="Coming up">'
            + (f'<div class="nh-dates"><h2>Coming up</h2><ul>{dates}</ul><a href="/news/key-dates/">All key dates</a></div>' if dates else "")
            + ccb + "</section>") if (dates or ccb) else ""

    seen, rec_cards = set(), []
    for r in NX.recall_rows():
        slug = r["link"].strip("/").split("/")[-1].split("#")[0]
        n = by_slug.get(slug)
        if not n or slug in top_slugs or slug in seen:
            continue
        seen.add(slug)
        src, alt = P.photo(n, allow_alt=False)
        media = f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">' if src else '<span class="nh-tile nh-bg-rec"></span>'
        rec_cards.append(f'<li><a class="nh-sq" href="{esc(r["link"])}"><span class="nh-img">{media}</span>'
                         f'<span class="nh-meta">{esc(r["brand"])} · {short_date(r["date"])}</span><span class="nh-h">{esc(r["product"])}</span>'
                         f'<span class="nh-why">{esc(r["reason"])}</span></a></li>')
        if len(rec_cards) == 5:
            break
    recalls = (f'<section class="nh-sec" aria-labelledby="nh-rec-h"><div class="nh-head"><h2 id="nh-rec-h"><i class="nh-dot nh-d-rec"></i>Recalls to check</h2>'
               f'<a href="/news/recalls/">See all recalls</a></div><ul class="nh-row">{"".join(rec_cards)}</ul></section>') if rec_cards else ""

    wk = NX.newest_weekend(B)
    outs, out_slugs = [], set()
    if wk and not NX.is_redirected(wk):
        src, alt = P.photo(wk, allow_alt=False)
        end = NX.weekend_end(wk).isoformat()
        media = f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy">' if src else '<span class="nh-tile nh-bg-out"></span>'
        outs.append(f'<li data-wk-end="{end}"><a class="nh-tall" href="/news/{NX.WEEKEND_SLUG}/">{media}<span class="nh-shade"></span>'
                    f'<span class="nh-cap"><span class="nh-when">{esc(NX.weekend_label(wk).rsplit(",", 1)[0])}</span><span class="nh-h">Things to do in Vancouver this weekend</span></span></a></li>')
    for n in NX.live_items(B):
        if len(outs) >= 5:
            break
        if B["news_topic"](n) != "Things to do" or NX._WK.match(n["slug"]) or n["slug"] in WEEKEND_SKIP or n.get("ends") and date.fromisoformat(n["ends"]) < NX.TODAY:
            continue
        src, alt = P.photo(n)
        if not src:
            continue
        out_slugs.add(n["slug"])
        outs.append(f'<li><a class="nh-tall" href="/news/{n["slug"]}/"><img src="{esc(src)}" alt="{esc(alt)}" loading="lazy"><span class="nh-shade"></span>'
                    f'<span class="nh-cap"><span class="nh-when">{when(B, n)}</span><span class="nh-h">{esc(n["title"])}</span></span></a></li>')
    weekend = (f'<section class="nh-sec" aria-labelledby="nh-wk-h"><div class="nh-head"><h2 id="nh-wk-h"><i class="nh-dot nh-d-out"></i>This weekend with kids '
               f'<span class="nh-wkd" data-wkd></span></h2><a href="/news/{NX.WEEKEND_SLUG}/">Weekend guide</a></div><ul class="nh-row nh-row-tall">{"".join(outs)}</ul></section>') if outs else ""

    shown = top_slugs | seen | out_slugs
    rest = [n for n in items if n["slug"] not in shown]
    latest = (f'<section class="nh-sec" aria-labelledby="latest"><div class="nh-head"><h2 id="latest">Latest</h2></div>'
              f'<ul class="nh-grid">{"".join(card(P, n) for n in rest)}</ul>{pager_html}</section>')
    return top, week, latest, soon, recalls, weekend, P


def credits(P):
    if not P.credits:
        return ""
    return f'<p class="nh-credits">Card photos on this page that aren\'t from the story itself: {esc("; ".join(dict.fromkeys(P.credits)))}.</p>'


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
document.querySelectorAll('[data-wk-end]').forEach(function(el){var e=el.getAttribute('data-wk-end').split('-');if(today>Date.UTC(+e[0],+e[1]-1,+e[2]))el.remove();});
var w=document.querySelector('[data-wkd]');
if(w){var dow=new Date(today).getUTCDay(),off=dow===0?-2:(dow===6?-1:5-dow),fri=new Date(today+off*864e5),sun=new Date(fri.getTime()+2*864e5);
  w.textContent='\u00b7 '+M[fri.getUTCMonth()]+' '+fri.getUTCDate()+' to '+(sun.getUTCMonth()!==fri.getUTCMonth()?M[sun.getUTCMonth()]+' ':'')+sun.getUTCDate();}
var c=document.querySelector('[data-ccb]');
if(c){try{var L=JSON.parse(c.getAttribute('data-ccb')),n=null;for(var i=0;i<L.length;i++){var q=L[i].split('-');if(Date.UTC(+q[0],+q[1]-1,+q[2])>=today){n=q;break;}}
  if(n){var nd=new Date(Date.UTC(+n[0],+n[1]-1,+n[2]));c.querySelector('.nh-ccb-d b').textContent=M[nd.getUTCMonth()]+' '+nd.getUTCDate();
  c.querySelector('.nh-ccb-d span').textContent=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'][nd.getUTCDay()];}else{c.remove();}}catch(e){}}
})();
</script>"""
