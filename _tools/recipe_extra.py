"""Recipes: filters, collection pages, meal plan page, toddler plate box, cooking tools (recipe Briefs 2 to 4).
Added by Claude on Dec 20, 2026. See CLAUDE-CHANGES.md. build.py imports it as _RX.

Aanchal's own words go in TODDLER (toddler plate box per recipe), NOTE (her note per recipe) and COLLECTION_INTRO_AANCHAL.
Nothing shows for a recipe until its entry is filled in. Allergen-free filters (nut-free, gluten-free) are left out on purpose:
they need Aanchal to check every recipe first (see "Recipes - allergen check for Aanchal.md")."""
import html, json, re

esc = lambda t: html.escape(t or "")

# ---- facts read from each recipe's own text (checked by hand on Dec 20, 2026) ----
PRESSURE = {"weeknight-moong-dal-tadka", "one-pot-vegetable-khichdi-toddler", "easy-chana-masala-instant-pot", "sunday-rajma-chawal",
            "south-indian-sambar-recipe-vegetable", "dal-palak-recipe-spinach-dal"}          # method says pressure cooker or Instant Pot
FREEZER = {"one-pot-vegetable-khichdi-toddler", "mini-besan-chilla-toddler-finger-food", "sunday-rajma-chawal", "south-indian-sambar-recipe-vegetable",
           "matar-paneer-recipe-punjabi-style", "dal-palak-recipe-spinach-dal", "keema-matar-recipe-toddlers-mild-ground-meat-peas",
           "homemade-paneer-recipe-soft-paneer-toddlers"}                                    # recipe's own tips or FAQs say it freezes
NONVEG = re.compile(r"\b(chicken|mutton|lamb|beef|pork|fish|prawns?|shrimp|keema|ground meat|eggs?)\b", re.I)


def total(r):
    return r["prep"] + r["cook"]


def is_veg(r):
    return not any(NONVEG.search(i) for i in r["ingredients"])


def tags(r):
    t = []
    if total(r) <= 30: t.append("30")
    if is_veg(r): t.append("veg")
    if r.get("pressure") or r["slug"] in PRESSURE: t.append("pc")   # new recipes: set "pressure": True (see SITE-RULES.md)
    if r.get("freezer") or r["slug"] in FREEZER: t.append("freezer")  # new recipes: set "freezer": True
    return t


FILTERS = [("30", "30 minutes or less"), ("veg", "Vegetarian"), ("pc", "Pressure cooker or Instant Pot"), ("freezer", "Freezer-friendly")]
COLLECTIONS = [
    ("30-minute", "30-minute Indian dinners and meals", "30", "Indian recipes that take 30 minutes or less from start to finish, for the busiest weeknights."),
    ("vegetarian", "Vegetarian Indian recipes", "veg", "Vegetarian South Asian recipes: dals, sabzis, paneer, rice dishes and breakfasts, most with a mild toddler portion."),
    ("instant-pot", "Instant Pot and pressure cooker Indian recipes", "pc", "Indian recipes that cook in a pressure cooker or Instant Pot, with stovetop times too."),
    ("freezer-friendly", "Freezer-friendly Indian recipes", "freezer", "Indian recipes that freeze well, so one cook gives you dinner on a later night. Each recipe says how to freeze and reheat it."),
]
COLLECTION_INTRO_AANCHAL = {s: "" for s, *_ in COLLECTIONS}

# ---- Aanchal's own words (empty until she writes them) ----
# TODDLER["slug"] = {"age": "From 12 months", "step": "1.3", "texture": "...", "allergens": ["dairy"]}
TODDLER = {}
NOTE = {}       # NOTE["slug"] = "her own note for this recipe"
HEALTH_CANADA = "https://www.canada.ca/en/health-canada/services/canada-food-guide/resources/infant-feeding/nutrition-healthy-term-infants-recommendations-birth-six-months/6-24-months.htm"

# ---- "This season" row on /recipes/: set SEASON to one key of SEASONS, or None to hide the row ----
SEASONS = {"freezer": ("Cook once, eat twice this winter", "freezer"), "lunchbox": ("Back-to-school lunchbox", "lunchbox"),
           "diwali": ("Diwali sweets and snacks", "diwali")}
DIWALI = ["gulab-jamun-recipe-milk-powder", "indian-rice-pudding-recipe-kheer", "vegetable-pakora-recipe-crispy", "puri-recipe-soft-puffy-whole-wheat-poori"]
SEASON = "freezer"

# ---- the plan in /guides/weeknight-dinner-plan.pdf (same list as _tools/make_guide.py; keep both in step) ----
PLAN = [("Sunday", "sunday-rajma-chawal", "Big pot. Freeze half for next week."),
        ("Monday", "easy-chana-masala-instant-pot", "Make extra for Tuesday's lunchbox."),
        ("Tuesday", "weeknight-moong-dal-tadka", "30 minutes, no soaking."),
        ("Wednesday", "paneer-bhurji-lunchbox-wrap", "Dinner tonight, wraps for tomorrow."),
        ("Thursday", "dry-aloo-gobi-sabzi", "With dal from Tuesday or roti."),
        ("Friday", "one-pot-vegetable-khichdi-toddler", "One pot, everyone eats the same thing."),
        ("Saturday", "mini-besan-chilla-toddler-finger-food", "Breakfast-for-dinner night."),
        ("Any morning", "vegetable-upma-breakfast", "A warm breakfast before work.")]
PLAN_TIPS = ["Sunday: soak the rajma Saturday night, cook it Sunday, and chop onions for the first half of the week.",
             "Keep canned chickpeas, frozen peas and a block of paneer on hand. They save most weeknights.",
             "Pull out a toddler bowl before adding chilli. One pot, two spice levels.",
             "Leftovers are lunch. Every dinner here packs well for work the next day."]
PATHS, MOD = [], {}


def filter_bar():
    return ('<div class="r-filters" role="group" aria-label="Filter recipes">' + "".join(
        f'<button type="button" class="chip" data-f="{k}" aria-pressed="false">{esc(n)}</button>' for k, n in FILTERS) + "</div>")


FILTER_JS = """<script>(function(){var q=document.getElementById('rQ'),on={};
function run(){var v=q?q.value.trim().toLowerCase():'',n=0,keys=Object.keys(on).filter(function(k){return on[k]});
document.querySelectorAll('.r-all .r-card').forEach(function(c){var g=' '+(c.dataset.g||'')+' ',ok=(!v||c.dataset.s.indexOf(v)>-1)&&keys.every(function(k){return g.indexOf(' '+k+' ')>-1});c.hidden=!ok;if(ok)n++});
document.querySelectorAll('.r-all .r-cat').forEach(function(h){var g=h.nextElementSibling,any=[].some.call(g.children,function(c){return !c.hidden});h.hidden=g.hidden=!any});
var none=document.getElementById('rNone');if(none)none.hidden=n>0;var busy=!!v||keys.length;document.querySelectorAll('.r-quick,.r-season').forEach(function(e){e.hidden=busy})}
if(q)q.addEventListener('input',run);
document.querySelectorAll('.r-filters button').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.f;on[k]=!on[k];b.setAttribute('aria-pressed',on[k]);
(window.dataLayer=window.dataLayer||[]).push({event:'recipe_filter',filter:k});run()})})})();</script>"""


def collection_links():
    return ('<p class="r-colls">Collections: ' + " · ".join(f'<a href="/recipes/{s}/">{esc(t.replace(" Indian", "").replace(" recipes", "").replace(" dinners and meals", " meals"))}</a>'
                                                          for s, t, *_ in COLLECTIONS) + ' · <a href="/recipes/meal-plan/">Weeknight meal plan</a></p>')


def season_row(recipes, r_card):
    if not SEASON or SEASON not in SEASONS:
        return ""
    title, key = SEASONS[SEASON]
    if key == "diwali":
        items = [r for s in DIWALI for r in recipes if r["slug"] == s]
    elif key == "lunchbox":
        items = [r for r in recipes if r.get("cat") == "Lunchbox"]
    else:
        items = [r for r in recipes if key in tags(r)]
    if not items:
        return ""
    more = f' <a class="r-more" href="/recipes/{"freezer-friendly" if key == "freezer" else "lunchbox"}/">See all</a>' if key in ("freezer", "lunchbox") else ""
    return (f'<div class="r-season"><h2 class="r-cat">{esc(title)}{more}</h2><div class="r-grid scroller">{"".join(r_card(r) for r in items[:6])}</div></div>')


# ---- recipe page parts ----
def toddler_box(r):
    t = TODDLER.get(r["slug"])
    if not t:
        return ""
    rows = []
    if t.get("age"): rows.append(f"<li><strong>From:</strong> {esc(t['age'])}</li>")
    if t.get("step"): rows.append(f'<li><strong>Take out the toddler portion:</strong> after <a href="#step-{esc(t["step"]).replace(".", "-")}">step {esc(t["step"])}</a></li>')
    if t.get("texture"): rows.append(f"<li><strong>Texture and cutting:</strong> {esc(t['texture'])}</li>")
    if t.get("allergens"): rows.append(f"<li><strong>Contains:</strong> {esc(', '.join(t['allergens']))}</li>")
    return (f'<aside class="toddler-box" id="toddler"><h2>Toddler plate</h2><ul>{"".join(rows)}</ul>'
            f'<p class="tb-note">For children under 2, use little or no salt or sugar, and no honey under 12 months '
            f'(<a href="{HEALTH_CANADA}" rel="noopener">Health Canada</a>). Check with your doctor about allergies.</p></aside>')


def toddler_step(r):
    t = TODDLER.get(r["slug"])
    return t.get("step", "") if t else ""


def note_box(r):
    n = (NOTE.get(r["slug"]) or "").strip()
    if not n:
        return ""
    return (f'<aside class="from-a"><img src="/images/aanchal-kitchen.jpg" alt="Aanchal with her son"><div><strong>A note from me</strong>'
            f'<p>{esc(n)}</p></div></aside>')


def card_tools(r, site):
    from urllib.parse import quote
    url = f"{site}/recipes/{r['slug']}/"
    mail = f"mailto:?subject={quote('Recipe: ' + r['title'], safe='')}&body={quote(r['title'] + chr(10) + url, safe='')}"
    return (f'<p class="rc-extra"><button type="button" class="btn btn-ghost-dark wake-btn" aria-pressed="false" hidden>Keep screen on</button> '
            f'<a class="btn btn-ghost-dark" href="{mail}" onclick="(window.dataLayer=window.dataLayer||[]).push({{event:\'recipe_save\'}})">Email me this recipe</a></p>')


WAKE_JS = """<script>(function(){var b=document.querySelector('.wake-btn');if(!b||!('wakeLock' in navigator))return;b.hidden=false;var lock=null;
function rel(){if(lock){lock.release();lock=null}b.setAttribute('aria-pressed','false');b.textContent='Keep screen on'}
b.addEventListener('click',function(){if(lock){rel();return}navigator.wakeLock.request('screen').then(function(l){lock=l;b.setAttribute('aria-pressed','true');b.textContent='Screen stays on';
l.addEventListener('release',function(){lock=null;b.setAttribute('aria-pressed','false');b.textContent='Keep screen on'})}).catch(function(){})});
document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&b.getAttribute('aria-pressed')==='true'&&!lock){b.click()}})})();</script>"""


def highlight_step(howto, r):
    s = toddler_step(r)
    if not s:
        return howto
    return howto.replace(f'<li id="step-{s.replace(".", "-")}">', f'<li id="step-{s.replace(".", "-")}" class="toddler-step">', 1)


def crumb_ld(site, items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": nm, "item": site + u} for i, (nm, u) in enumerate(items, 1)]}) + "</script>\n"


def build(B):
    write, head, header, footer, page_title, r_card, RECIPES, SITE, iso = (B[k] for k in ("write", "head", "header", "footer", "page_title", "r_card", "RECIPES", "SITE", "iso"))
    by = {r["slug"]: r for r in RECIPES}
    for slug, title, key, intro in COLLECTIONS:
        items = sorted([r for r in RECIPES if key in tags(r)], key=total)
        path = f"/recipes/{slug}/"
        text = COLLECTION_INTRO_AANCHAL.get(slug) or intro
        ld = crumb_ld(SITE, [("Home", "/"), ("Recipes", "/recipes/"), (title, path)]) + '<script type="application/ld+json">' + json.dumps(
            {"@context": "https://schema.org", "@type": "ItemList", "name": title, "itemListElement": [
                {"@type": "ListItem", "position": i, "url": f'{SITE}/recipes/{r["slug"]}/'} for i, r in enumerate(items, 1)]}) + "</script>\n"
        body = (f'<section><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/recipes/">Recipes</a> › {esc(title)}</nav>'
                f'<p class="r-cat-intro">{esc(text)}</p><div class="r-grid">{"".join(r_card(r) for r in items)}</div>{collection_links()}'
                f'<p><a href="/recipes/">All recipes</a></p></div></section>')
        write(path, head(title, f"{len(items)} {text[:120]}", path, ld) + header("/recipes/") + page_title(esc(title), f"{len(items)} recipes") + body + B["NEWS"] + footer())
        PATHS.append(path)
        if items:
            MOD[path] = max(iso(r, "updated") for r in items)
    # meal plan page
    path = "/recipes/meal-plan/"
    rows = "".join(f'<tr><th scope="row">{esc(d)}</th><td><a href="/recipes/{s}/">{esc(by[s]["title"])}</a></td><td>{total(by[s])} min</td><td>{esc(n)}</td></tr>'
                   for d, s, n in PLAN if s in by)
    tips = "".join(f"<li>{esc(t)}</li>" for t in PLAN_TIPS)
    title = "Weeknight Indian dinner plan for working moms"
    desc = "One week of South Asian dinners that fit around a full-time job and a toddler, with a shopping list. Free PDF."
    ld = crumb_ld(SITE, [("Home", "/"), ("Recipes", "/recipes/"), ("Meal plan", path)]) + '<script type="application/ld+json">' + json.dumps(
        {"@context": "https://schema.org", "@type": "ItemList", "name": title, "itemListElement": [
            {"@type": "ListItem", "position": i, "url": f'{SITE}/recipes/{s}/', "name": by[s]["title"]} for i, (d, s, n) in enumerate(PLAN, 1) if s in by]}) + "</script>\n"
    body = (f'<section><div class="wrap prose"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/recipes/">Recipes</a> › Meal plan</nav>'
            f'<p>This is the plan I actually use: one Sunday cook, quick weeknights, and toddler portions pulled out before the chilli goes in. '
            f'The free PDF has the week at a glance, a shopping list and all 8 recipes.</p>'
            f'<p><a class="btn" href="/guides/weeknight-dinner-plan.pdf" download>Get the free PDF</a></p>'
            f'<h2>The week at a glance</h2><div class="tbl-scroll" role="region" aria-label="Week at a glance" tabindex="0"><table class="glance"><thead><tr>'
            f'<th scope="col">Day</th><th scope="col">What we eat</th><th scope="col">Time</th><th scope="col">Note</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<h2>How I make it work</h2><ul>{tips}</ul>'
            f'<h2>What\'s in the PDF</h2><ul><li>The week at a glance</li><li>A shopping list by aisle: lentils and grains, fresh, spices, fats</li><li>All 8 recipes, ready to print</li></ul>'
            f'{collection_links()}</div></section>')
    write(path, head(title, desc, path, ld) + header("/recipes/") + page_title("The weeknight dinner plan", "One week of South Asian dinners for a working family, toddler included.") + body + B["NEWS"] + footer())
    PATHS.append(path)
    MOD[path] = max(iso(by[s], "updated") for d, s, n in PLAN if s in by)
    return PATHS
