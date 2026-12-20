"""Blog: topics, topic pages, the new /blog/ hub, Keep reading, search and post extras (blog Briefs 2 to 4).
Added by Claude on Dec 20, 2026. See CLAUDE-CHANGES.md. build.py uses it for /blog/ and every post.

To set up a NEW post (in content.py), add it to POST_TOPIC below (main topic, optional second). Optional post fields:
  "seo_title"     search title, separate from the on-page H1 (only set after Anuj and Aanchal approve it)
  "short_answer"  2 or 3 sentences shown in a box under the byline (evergreen posts only; Aanchal writes it)
  "transcripts"   {"<YouTube id>": "transcript text"} shown under the video in a "Read the transcript" toggle
  "site_link"     ("Label", "/path/") card in Keep reading, instead of the topic's default
  "featured"      True to show in "Start here" on /blog/ (when any post has it, it replaces START_HERE below)
Aanchal's own words go in TOPIC_INTRO_AANCHAL (topic page intros) and TOPIC_OFFER (free download per topic)."""
import html, json, os, re

TOPICS = [("working-mom-life", "Working mom life"), ("marriage", "Marriage and partnership"), ("desi-family-life", "Desi family life"),
          ("postpartum", "Postpartum and early motherhood"), ("women-and-choice", "Women, choice and self-worth"),
          ("fitness", "Fitness for moms"), ("vancouver-family-life", "Family life in Vancouver")]
TNAME = dict(TOPICS)
TOPIC_INTRO = {   # neutral one-liners; Aanchal's own 2-3 sentences go in TOPIC_INTRO_AANCHAL and replace these
    "working-mom-life": "Essays on working full time with a little one: guilt, ambition, time and the choices behind them.",
    "marriage": "Essays on marriage, partnership and sharing the load at home.",
    "desi-family-life": "Essays on South Asian family life: expectations, in-laws, 'log kya kahenge' and breaking old cycles.",
    "postpartum": "Essays on postpartum, the mental load and the identity shift of early motherhood.",
    "women-and-choice": "Essays on women's choices, self-worth and freedom to pick career, home or both.",
    "fitness": "Essays on fitness for busy moms: training like a woman and finding the time.",
    "vancouver-family-life": "Family life in Vancouver: outings with toddlers and weeknight dinners kids eat.",
}
TOPIC_INTRO_AANCHAL = {s: "" for s, _ in TOPICS}
TOPIC_OFFER = {   # free download shown with the signup on that topic's posts and page; Aanchal writes the first two
    "postpartum": {"title": "Our postpartum plan: who does what in the first six weeks", "url": ""},
    "working-mom-life": {"title": "Going back to work after mat leave in B.C.: a checklist", "url": ""},
    "vancouver-family-life": {"title": "the free weeknight dinner plan", "url": "/guides/weeknight-dinner-plan.pdf"},
}
SITE_LINK = {     # one card in Keep reading, by main topic
    "postpartum": ("EI maternity leave: what the court ruling means", "/news/ei-maternity-leave-job-loss-ruling-ottawa-wont-appeal/"),
    "working-mom-life": ("EI maternity leave: what the court ruling means", "/news/ei-maternity-leave-job-loss-ruling-ottawa-wont-appeal/"),
    "vancouver-family-life": ("Things to do with kids in Vancouver this weekend", "/news/this-weekend-vancouver-kids/"),
}
POST_TOPIC = {
    "working-mom-vs-stay-at-home-mom-guilt": "working-mom-life", "pause-persist-pivot-3-ps-busy-moms": "working-mom-life",
    "skills-over-looks-women-at-work": "working-mom-life", "motherhood-trap-palki-sharma-working-moms": "working-mom-life",
    "50-50-marriage-is-accounting-not-companionship": "marriage", "is-marriage-patriarchal-name-change-after-wedding": "marriage",
    "successful-women-marriage-sandeep-das": "marriage", "why-are-women-always-expected-to-serve": "marriage",
    "aurat-hi-aurat-ki-dushman-hai-women-supporting-women": "desi-family-life", "beauty-standards-marriageable-women-break-the-cycle": "desi-family-life",
    "log-kya-kahenge-stop-letting-it-decide-for-women": "desi-family-life", "indian-parents-we-gave-you-freedom": "desi-family-life",
    "patriarchal-bargain-saloni-khanna-women-and-money": "desi-family-life",
    "mother-in-law-is-not-your-postpartum-plan": "postpartum", "touched-out-moms-mental-load-at-night": "postpartum",
    "raising-a-child-starts-with-working-on-yourself": "postpartum", "kiara-advani-postpartum-identity-shift": "postpartum",
    "raise-your-girls-to-choose-raise-your-boys-to-respect-it": "women-and-choice", "real-freedom-let-women-choose-career-home-or-both": "women-and-choice",
    "stop-saying-just-a-housewife-homemaker-worth": "women-and-choice", "real-empowerment-self-worth-not-competing-with-men": "women-and-choice",
    "our-mothers-fought-for-stability-we-fought-for-identity": "women-and-choice", "feminism-in-reverse-sandeep-das-raj-shamani": "women-and-choice",
    "your-peace-is-expensive-protect-it": "women-and-choice", "win-your-next-choice-habits-for-busy-moms": "women-and-choice",
    "year-end-reflection-how-far-youve-come": "women-and-choice",
    "stop-copying-men-in-the-gym-womens-fitness": "fitness", "moms-dont-find-time-to-work-out-we-steal-it": "fitness",
    "hana-baby-adventure-world-new-westminster-screen-free-play": "vancouver-family-life",
    "vegetarian-indian-dinners-kids-enjoy-week-plan": "vancouver-family-life",
}
START_HERE = ["mother-in-law-is-not-your-postpartum-plan", "working-mom-vs-stay-at-home-mom-guilt", "log-kya-kahenge-stop-letting-it-decide-for-women",
              "touched-out-moms-mental-load-at-night", "50-50-marriage-is-accounting-not-companionship"]
HUB_LINE = "Honest essays for desi working moms in Canada. Real stories, Canadian facts, and both sides of the argument."
PER_PAGE = 12
PATHS, MOD = [], {}
esc = lambda t: html.escape(t or "")


def topic_of(p):
    t = p.get("topic") or POST_TOPIC.get(p["slug"])
    return t if t in TNAME else None


def crumbs_html(t=None):
    return ('<nav class="crumbs" aria-label="Breadcrumb"><a href="/blog/">Blog</a>'
            + (f' › <a href="/blog/topic/{t}/">{esc(TNAME[t])}</a>' if t else "") + "</nav>")


def crumb_ld(site, items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": nm, "item": site + u} for i, (nm, u) in enumerate(items, 1)]}) + "</script>\n"


def chips(cur=None):
    return ('<nav class="nchips" aria-label="Blog topics">' + "".join(
        f'<a href="/blog/topic/{s}/"{" aria-current=page" if s == cur else ""}>{esc(n)}</a>' for s, n in TOPICS) + "</nav>")


def topic_chip(p):
    t = topic_of(p)
    return f'<p class="b-topic"><a class="b-chip" href="/blog/topic/{t}/">{esc(TNAME[t])}</a></p>' if t else ""


def short_answer(p):
    t = (p.get("short_answer") or "").strip()
    return f'<aside class="short-answer"><h2>The short answer</h2><p>{esc(t)}</p></aside>' if t else ""


def add_transcripts(p, body):
    for vid, text in (p.get("transcripts") or {}).items():
        if not text.strip():
            continue
        paras = "".join(f"<p>{esc(x)}</p>" for x in text.split("\n\n") if x.strip())
        m = re.search(r'(<iframe src="https://www\.youtube-nocookie\.com/embed/' + re.escape(vid) + r'".*?</p>)', body, re.S)
        if m:
            body = body.replace(m.group(1), m.group(1) + f'<details class="transcript"><summary>Read the transcript</summary>{paras}</details>', 1)
    return body


def faq_ld(p):
    qs = [q for b in p["blocks"] if b[0] == "faq" for q in b[1]]
    if not qs:
        return ""
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in qs]}) + "</script>\n"


def keep_reading(p, posts, b_row):
    t = topic_of(p)
    if not t:
        return ""
    others = [x for x in posts if x["slug"] != p["slug"] and topic_of(x) == t][:3]
    link = p.get("site_link") or SITE_LINK.get(t)
    if p["slug"] == "vegetarian-indian-dinners-kids-enjoy-week-plan":
        link = ("All recipes", "/recipes/")
    card = f'<p class="b-site"><a href="{esc(link[1])}">{esc(link[0])}</a></p>' if link else ""
    if not others and not card:
        return ""
    return (f'<section class="keep"><div class="wrap"><h2>Keep reading</h2><ul class="b-list">{"".join(b_row(x) for x in others)}</ul>{card}'
            f'<p><a href="/blog/topic/{t}/">More on {esc(TNAME[t].lower())}</a></p></div></section>')


def reply_form(subject):
    from urllib.parse import quote
    s = quote("Reply to: " + subject, safe="")
    return (f'<details class="b-reply"><summary class="btn">Reply to Aanchal</summary>'
            f'<form class="sp-tipform" onsubmit="(window.dataLayer=window.dataLayer||[]).push({{event:\'blog_reply\'}});var f=this,b=encodeURIComponent(f.msg.value+\'\\n\\nName: \'+(f.nm.value||\'\')+\'\\nAanchal may quote my reply, without my last name: \'+(f.ok.checked?\'Yes\':\'No\'));location.href=\'mailto:aanchal@nurturedbyaanchal.com?subject={s}&body=\'+b;return false">'
            '<label for="nm">Your first name</label><input id="nm" name="nm" maxlength="60">'
            '<label for="msg">Your reply</label><textarea id="msg" name="msg" rows="4" required maxlength="3000"></textarea>'
            '<label class="b-ok"><input type="checkbox" name="ok"> Aanchal may quote my reply, without my last name, in a future post</label>'
            '<p class="sp-sub">This opens your email app with your reply ready to send to Aanchal. Replies are never published on the site without your OK.</p>'
            '<button class="btn" type="submit">Open my email to send</button></form></details>')


def offer_line(t):
    o = TOPIC_OFFER.get(t) if t else None
    if o and o.get("url"):
        return f'<p class="b-offer">Free for readers: <a href="{esc(o["url"])}">{esc(o["title"])}</a>.</p>'
    return ""


def search_box():
    return ('<div class="b-search"><label for="bQ" class="sr-lab">Search the blog</label><input id="bQ" type="search" placeholder="Search essays, e.g. in-laws or guilt" autocomplete="off">'
            '<ul class="b-list b-results" id="bRes" hidden></ul></div>'
            '<script>(function(){var q=document.getElementById("bQ"),r=document.getElementById("bRes"),D=null;'
            'function esc(s){return s.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
            'var sent=0;function run(){var t=q.value.trim().toLowerCase();if(!t){r.hidden=true;return}if(!sent){sent=1;(window.dataLayer=window.dataLayer||[]).push({event:"blog_search"})}if(!D){fetch("/data/blog-search.json").then(function(x){return x.json()}).then(function(d){D=d;run()});return}'
            'var w=t.split(/\\s+/),hits=D.filter(function(p){return w.every(function(x){return p.x.indexOf(x)>=0})}).slice(0,12);'
            'r.innerHTML=hits.length?hits.map(function(p){return\'<li class="b-row"><a href="/blog/\'+p.s+\'/"><span><strong>\'+esc(p.t)+\'</strong><small>\'+esc(p.c)+\' · \'+esc(p.d)+\'</small></span></a></li>\'}).join(""):"<li>No essays match. Try another word.</li>";r.hidden=false}'
            'q.addEventListener("input",run)})();</script>')


def write_search_index(root, posts):
    out = []
    for p in posts:
        txt = " ".join(re.sub(r"<[^>]+>", " ", str(b[1])) for b in p["blocks"] if b[0] in ("p", "h", "quote", "faq"))
        t = topic_of(p)
        out.append({"s": p["slug"], "t": p["title"], "c": TNAME.get(t, ""), "d": p["date_label"],
                    "x": " ".join((p["title"] + " " + p["summary"] + " " + txt).lower().split())[:6000]})
    json.dump(out, open(os.path.join(root, "data", "blog-search.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


def build(B):
    """Writes /blog/ (with /blog/page/N/) and the 7 topic pages. Returns paths for the sitemap."""
    write, head, header, footer, b_row, posts, SITE = B["write"], B["head"], B["header"], B["footer"], B["b_row"], B["POSTS_BY_DATE"], B["SITE"]
    write_search_index(".", posts)
    feat = [p for p in posts if p.get("featured")] or [next(p for p in posts if p["slug"] == s) for s in START_HERE if any(p["slug"] == s for p in posts)]
    pages = max(1, -(-len(posts) // PER_PAGE))
    for page in range(1, pages + 1):
        chunk = posts[(page - 1) * PER_PAGE: page * PER_PAGE]
        path = "/blog/" if page == 1 else f"/blog/page/{page}/"
        nav = ""
        if pages > 1:
            u = lambda k: "/blog/" if k == 1 else f"/blog/page/{k}/"
            nav = ('<nav class="pager" aria-label="More essays">' + (f'<a rel="prev" href="{u(page - 1)}">Newer essays</a>' if page > 1 else "")
                   + f'<span>Page {page} of {pages}</span>' + (f'<a rel="next" href="{u(page + 1)}">Older essays</a>' if page < pages else "") + "</nav>")
        top = ""
        if page == 1:
            top = (f'<p class="b-lead">{esc(HUB_LINE)}</p>'
                   f'<p class="b-by"><img src="/{B["PHOTOS"]["about"]}" alt="Aanchal Bathija" width="44" height="44" loading="lazy"><span>Written by <a href="/about/">Aanchal Bathija</a>, a working mom in Vancouver.</span></p>'
                   f'<h2>Start here</h2><ul class="b-list">{"".join(b_row(p) for p in feat)}</ul><h2>Topics</h2>{chips()}{search_box()}')
        body = (f'<section><div class="wrap bhub"><h1>Blog{"" if page == 1 else f": page {page}"}</h1>{top}'
                f'<h2 id="latest">Latest</h2><ul class="b-list">{"".join(b_row(p) for p in chunk)}</ul>{nav}</div></section>' + B["NEWS"])
        ld = crumb_ld(SITE, [("Home", "/"), ("Blog", "/blog/")]) + '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "CollectionPage",
              "name": "Blog by Aanchal Bathija", "url": SITE + path, "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i, "url": f'{SITE}/blog/{x["slug"]}/', "name": x["title"]} for i, x in enumerate(chunk, 1)]}}) + "</script>\n"
        title = "Blog: honest essays for desi working moms" if page == 1 else f"Blog, page {page}"
        desc = HUB_LINE if page == 1 else f"More essays by Aanchal Bathija, page {page} of {pages}."
        write(path, head(title, desc, path, ld) + header("/blog/") + body + footer())
        if page > 1:
            PATHS.append(path)
    for s, n in TOPICS:
        lst = [p for p in posts if topic_of(p) == s]
        path = f"/blog/topic/{s}/"
        intro = TOPIC_INTRO_AANCHAL.get(s) or TOPIC_INTRO[s]
        body = (f'<section><div class="wrap bhub">{crumbs_html()}<h1>{esc(n)}</h1><p class="b-lead">{esc(intro)}</p>{chips(s)}{search_box()}'
                f'<ul class="b-list">{"".join(b_row(p) for p in lst)}</ul>{offer_line(s)}</div></section>' + B["NEWS"])
        ld = crumb_ld(SITE, [("Home", "/"), ("Blog", "/blog/"), (n, path)]) + '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "CollectionPage",
              "name": f"{n}: essays by Aanchal", "url": SITE + path, "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i, "url": f'{SITE}/blog/{x["slug"]}/', "name": x["title"]} for i, x in enumerate(lst, 1)]}}) + "</script>\n"
        title = f"{n}: essays by Aanchal"
        write(path, head(title, f"{intro} By Aanchal Bathija.", path, ld) + header("/blog/") + body + footer())
        PATHS.append(path)
        if lst:
            MOD[path] = B["iso"](lst[0], "updated")
    return PATHS


def style_pushback(body):
    """Wraps each 'The fair pushback' section (heading to the next heading) in a box, so it reads as the other side."""
    out, i = [], 0
    for m in re.finditer(r'<h2 id="the-fair-pushback[^"]*">', body):
        if m.start() < i:
            continue
        cands = [body.find(t, m.end()) for t in ("<h2 ", '<div class="ask', '<div class="faqs"')]
        end = min([c for c in cands if c != -1] or [len(body)])
        out.append(body[i:m.start()] + '<div class="pushback">' + body[m.start():end].rstrip() + "</div>\n    ")
        i = end
    return "".join(out) + body[i:]


def post_crumb_ld(site, p):
    t = topic_of(p)
    items = [("Home", "/"), ("Blog", "/blog/")] + ([(TNAME[t], f"/blog/topic/{t}/")] if t else []) + [(p["title"], f'/blog/{p["slug"]}/')]
    return crumb_ld(site, items)


def page_crumbs(p):
    return crumbs_html(topic_of(p))
