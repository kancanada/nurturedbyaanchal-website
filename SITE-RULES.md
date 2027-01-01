# Site rules for nurturedbyaanchal.com

Set up Dec 20, 2026, at Anuj's request. Read this before you change anything in this repo.
Every writer, bot and person follows it: the Content Bot (Mikey), the Website Publisher, Ray, and any Claude.

## Who does what

| Who | Job | Touches |
|---|---|---|
| Mikey (Content Bot, runs on Anuj's Mac) | Writes new articles, news, recipes, guides, This week lines | Only the content files listed below. Pushes the work to a `held/YYYY-MM-DD` branch (never to `main`) and also saves the held-work patch doc. |
| "Publish held work" GitHub workflow | Publishes a `held/` branch minutes after Mikey pushes it | Same checks as the Publisher (`apply_held.py`). Opens an issue "Held work not published" if it can't. |
| Website Publisher (scheduled, 8 AM and 2 PM) | Publishes any held-work doc the workflow didn't (backup) | Runs `_tools/apply_held.py`, then commits and pushes. Writes no content and changes no design. |
| website-designer channel (Claude) | Design, page layouts, new features | Everything, but only when Anuj asks. Logs every change in `CLAUDE-CHANGES.md`. |
| Ray | Retired from the daily workflow on Dec 20, 2026 | Design changes now come through the website-designer channel. |

Signup forms stay as "email me to subscribe" links (Anuj, Dec 19, 2026). Don't add an email tool unless he asks.

## Files a writer may change

Only these. Anything else is a design or code file (see the next section).

- `_tools/content.py`: blog posts (`POSTS`) and recipes (`RECIPES`)
- `_tools/news.py`: news stories (`NEWS`)
- `_tools/recipe_extras.py`, `_tools/recipe_methods.py`: extra recipe details
- `_tools/photos.py`, `_tools/picks.py`, `_tools/newsletter.py`
- `_tools/guide_<name>.py`: a new weekend or seasonal guide, copied from `guide_template.py` (never edit the template)
- `_tools/recalls.json`, `_tools/key_dates.json`, `_tools/news_this_week.json`, `_tools/focal.json`
- New image files under `images/` (not `images/pins/`, which the pins workflow makes)

Don't hand-edit `sitemap.xml`, `news-sitemap.xml`, `llms.txt`, any `.html` page or `data/blog-search.json`. `python3 _tools/build.py` makes all of them.

## Files nobody changes without Anuj asking

- `_tools/build.py`, `_tools/*_extra.py`, `_tools/news_specials.py`, `_tools/news_hub.py`, `_tools/about_page.py`, `_tools/legal_pages.py` (terms, privacy, disclosure), `_tools/deals.py`, `_tools/recipe_cards.py`, `_tools/make_guide.py`, `_tools/xmas_guide.py`, `_tools/guide_template.py`
- Everything for schools: `_tools/school*.py`, `_tools/schools_*.py`, `_tools/school_*.json`, `data/`
- Everything for the childcare finder: `_tools/childcare*.py`, `assets/childcare.*`, `data/childcare*.json`, `.github/workflows/childcare-refresh.yml`. The data refreshes itself every Monday from B.C.'s open data; nobody edits listings by hand.
- Everything for the doctors and walk-in clinic finder: `_tools/doctors*.py`, `assets/doctors.*`, `data/doctors*.json`, `.github/workflows/doctors-refresh.yml`. The data refreshes itself every Monday from HealthLink BC's open data. Never add "accepting new patients", wait times, ratings or reviews (no official source we may reuse publishes them).
- `_tools/drafts.py` (drafts wait for Aanchal's approval; the Content Bot never edits, publishes or lists them)
- `_tools/check_site.py`, `_tools/apply_held.py`, `_tools/qa.py`, `_tools/pins*.py`, `_tools/social_images.py`
- `assets/` (CSS, JavaScript, fonts), `.github/`, `CNAME`, `robots.txt`, `ads.txt`, the IndexNow key file `a3d41164369bc0008949968f8b3f1e9d.txt`, `BingSiteAuth.xml` (Bing verification) and `_tools/indexnow.py`, `404.html` (made by `build.py`), this file
- The main menu (`NAV` in `build.py`, Anuj's own five groups since Jan 1, 2027: News, Entertainment, Things to do, For moms, B.C. directories) and the footer (`FOOT` in `build.py`)
- `_tools/work_with_me.py`: filled only through the website-designer channel, with Aanchal's own real figures, photo or media kit (never estimates). Each part stays hidden on the site until it is filled.

The Publisher refuses any held-work patch that touches these. Schools pages are made from data by `school_news.py` and the Sunday workflow, not by hand.

## Cookies and trackers (Anuj, Jan 1, 2027)

Nothing that tracks people loads until they press Accept on the cookie bar. `assets/consent.js` is the only file that may load Google Tag Manager, Google Analytics, AdSense, Instagram or YouTube. Never paste a tracker, pixel, ad or embed code into a page, a story or a template. For a Reel or a video in a blog post use the `ig` and `yt` blocks, which already ask first. Keep the "Cookie choices" button in the footer. If what loads changes, update `/privacy/` in the same push and raise `VERSION` in `consent.js` so people are asked again. The site is not an Amazon Associate: never write that it is.

The font (Poppins) loads from `assets/fonts/`, never from Google Fonts. Product picks link to the makers' own pages, and use only photos the site clearly may use: no Amazon links or Amazon photos.

## School rating words

The schools finder describes schools in words (well above, above, about, below, well below the B.C. average, or too few to compare), not the number out of 10. The cut-offs and wording live in one place: `BANDS` in `_tools/school_rules.py`. The finder (`assets/school-words.js`), the cards and "How ratings work" all read them from there. Change them only when Anuj asks, and only there. The number out of 10 and the rank stay on each school page.

## Where each kind of content goes (buckets)

**Blog posts** (`POSTS` in `content.py`): set `"topic"` to one of these seven names, exactly as written:
`Working mom life`, `Marriage and partnership`, `Desi family life`, `Postpartum and early motherhood`, `Women, choice and self-worth`, `Fitness for moms`, `Family life in Vancouver`.

**News stories** (`NEWS` in `news.py`): set `"topic"` to one of these seven:
`Recalls`, `Money and benefits`, `Schools and child care`, `Things to do`, `Entertainment`, `Health and safety`, `Work and leave`.
Every celebrity parent story is `Entertainment`, whatever its subject (money, screens, classes). Outings and events stay `Things to do`.
A recall story also gets a row in `recalls.json` (under `"rows"`: `date`, `product`, `brand`, `reason`, `category`, `link` to the story).
A dated deadline (benefit payment, school registration) also gets a row in `key_dates.json` (under `"dates"`: `date`, `label`, `source`, `source_url`).

**The home page is the news page** (Anuj, Jan 2027). `/news/` only sends people on to `/`; link to `/`, not `/news/`. Every story, topic page and older page
keeps its `/news/...` address. Aanchal's own page is `/about/`, made by `_tools/about_page.py` (a design file).

**The top of the home page**: the top story must have gone out today or yesterday, Vancouver time (Anuj, Dec 30, 2026: "Dont show stale content on top").
Nothing can be pinned there. To bring an older subject back to the top, write a new follow-up story. Never change an old story's `date` or `published`.
Mark the day's strongest story `"top_story": True` if it isn't the newest one with a `fact`.

**This week** on the home page: `news_this_week.json`. Set `"updated"` to today and keep 3 to 5 `"lines"` (`text`, `href` to a page on the site).

**Recipes** (`RECIPES` in `content.py`): set `"cat"` to one of these five:
`Weeknight dinners`, `Toddler meals`, `Lunchbox`, `Breakfast`, `Weekend`.
Collections fill themselves: 30-minute (prep + cook), vegetarian (from the ingredients). For the other two, add `"pressure": True` if it cooks in a pressure cooker or Instant Pot, and `"freezer": True` if it freezes well and the steps say how.

**Weekend guide**: a new `guide_weekend_<YYYYMMDD>.py` copied from `guide_template.py`. The one lasting weekend page links to the newest guide by itself.

**Schools pages**: not a writer's job. Don't add or edit them.

**Childcare pages** (`/childcare/`): not a writer's job either. They are made from B.C.'s open data. A news story about child care can link to `/childcare/` or a city page like `/childcare/surrey/`.

**Doctors pages** (`/doctors/`): not a writer's job. They are made from HealthLink BC's open data. A health news story can link to `/doctors/`, a city page like `/doctors/surrey/`, or `/doctors/emergency-departments/`.

## Required fields

The site check fails if any of these is missing or empty.

- **Blog post**: `slug`, `title`, `summary`, `date`, `date_label`, `blocks`, and a `topic` from the list above.
- **News story**: `slug`, `title`, `summary`, `date`, `date_label`, `blocks` (unless it uses a `layout`), `published` (full time, like `2026-12-21T06:00:00-07:00`), and if set, a `topic` from the list above.
- **Recipe**: `slug`, `title`, `summary`, `date`, `cat`, `prep`, `cook`, `servings`, `ingredients`. Also give it `steps`, `story` and `colour`, like the others.

## Times and dates (Vancouver time zone)

B.C. stopped changing its clocks: it has been on Pacific time, UTC-7, all year since Nov 1, 2026 (B.C. government).
So every full time on the site ends in **`-07:00`**, in winter too. Never write `-08:00` (that was the old winter offset).
This covers `published` and `updated` on news, blog posts and recipes, and event times in weekend guides.
Write the real Vancouver clock time, for example `2026-12-21T06:00:00-07:00` for 6 AM. The site check fails on any
`-08:00` time dated on or after March 8, 2026.

## News sitemap (Google News)

`news-sitemap.xml` is made by `python3 _tools/build.py` on every build, so every publish refreshes it: the stories published
in the last 2 days, newest first, at most 1,000, each a NewsArticle page. Nobody edits it by hand. Give each new story a
real `published` time (above) and publish it through the normal flow; the build adds it. On a static site the file only
changes when the site is rebuilt, so on a day with no publish it can list nothing, which is fine for Google.
The site check makes sure every entry has a built NewsArticle page whose date matches.

Also checked:
- `slug` is lowercase letters, numbers and hyphens, and is unique. Never change a slug or the `date` of something already published (it breaks links).
- `date` is `YYYY-MM-DD`.
- No placeholders left in: `[NEEDS ...]`, `TODO`, `lorem ipsum`, `[insert ...]`.
- Never invent Aanchal's experiences. Write "I tried" or "we use" only when her creator profile says so.

## What the automatic check looks for

`python3 _tools/check_site.py` runs on every push to GitHub (workflow "Site check"). It checks:
- the required fields and buckets above
- that key pages and their main features are still there (schools address box, name search and map, top 10 lists, compare tool, recall tracker, This week, blog Start here and search, recipe filters, meal plan, the topic and collection pages, about, contact, terms, privacy, disclosure, how we report)
- every post, recipe and news story has a built page and is in `sitemap.xml`
- every page has one H1, a title and a description, its internal links work and its structured data reads
- no page loads a tracker, ad code or social embed by itself, every page has the cookie bar and the Cookie choices button, and no page says the site is an Amazon Associate
- no page loads Google Fonts, or uses an Amazon short link or Amazon photo

If it fails, GitHub opens an issue titled "Site check failed", which emails the repo owner. Fix it before anything else.

**Important:** GitHub Pages publishes every push straight away, so a failing check does not stop a bad push going live. That is why the Publisher runs the same check before it pushes, and pushes only on PASS.

## Before every push

1. `python3 _tools/build.py`
2. `python3 _tools/check_site.py` must print PASS
3. `python3 _tools/qa.py` where it works (needs Playwright's browser)
4. Pull first: `git pull --rebase origin main`, then push.
5. Add a dated entry at the top of `CLAUDE-CHANGES.md` for any change that isn't routine daily content. Daily content is logged by its commit message ("Publish held work YYYY-MM-DD: ...").

## Keeping news going out every day (Dec 22, 2026)

Anuj wants news out every day, first. So nothing site-wide may hold all news again:
- **Mikey** runs `qa.py` only on the pages his work adds or changes. A QA problem that also shows on `main` without his
  work (header, footer, menu) is not his to fix and **never** makes his work a DRAFT: he notes it at the top of the
  patch and hands over as normal. DRAFT is only for problems in his own pages.
- **Mikey** pushes his work to `held/YYYY-MM-DD` (an extra one the same day: `held/YYYY-MM-DD-word`). The
  "Publish held work" workflow applies it with `apply_held.py`, builds, runs the site check and pushes to `main`.
  He still saves the patch doc, so the Publisher publishes it if the push didn't happen. `apply_held.py` sees work
  that is already live and just records it, so nothing goes out twice.
- **Site QA** workflow: runs `qa.py` on the main pages after every design push and every morning. If it fails it opens
  "Site QA failed" (emails Anuj), so a design bug gets fixed the same day instead of quietly holding news.
- **News alert** workflow: every hour. If no new news story has gone out in 24 hours it opens "No new news in 24 hours"
  (emails Anuj), and closes it once news is live again.
- **Publisher**: if one patch fails, it skips that patch, keeps going with the rest, and reports the failed one.

## Publishing held work (the Publisher's steps)

1. List the held-work patch docs named `Content Bot - Held work <date>.patch`, oldest first.
2. `python3 _tools/apply_held.py --pending "<name 1>" "<name 2>" ...` prints the ones not published yet. It skips anything already in `_tools/published_patches.txt`, anything dated on or before Dec 19, 2026, and anything marked DRAFT.
3. For each one, oldest first: save the doc to a file and run `python3 _tools/apply_held.py <file> "<doc name>"`.
   - Exit 0: applied, built, checked and recorded. Commit "Publish held work <date>: <short list>" (include `_tools/published_patches.txt`) and push.
   - Exit 2: it touches design or code files. Don't publish it. Tell Anuj.
   - Exit 3 or 4: it didn't apply, or the build or check failed. Undo with `git checkout -- . && git clean -fd _tools`, skip that patch, carry on with the next one, and tell Anuj which patch and why.
4. If nothing is pending, stop. Don't make an empty commit.
