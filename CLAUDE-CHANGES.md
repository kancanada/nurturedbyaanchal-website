# Changes made by Claude (website designer)

Anuj asked Claude, working from his "website-designer" channel, to build and publish the rest of the
schools, news, blog and recipes redesign directly in this repo. Ray (the "Website manager - Ray" chat)
and the daily Website Publisher keep working on the same code, so every change Claude makes is logged here.

**Dec 20, 2026: Ray's daily workflow is retired (Anuj's decision).** Mikey writes content, the Website Publisher
publishes it, and design changes come through the website-designer channel. The rules for everyone are in
`SITE-RULES.md`. Ray: if you work on the site again, read that file and the newest entries below first.

- Build on these changes. Don't undo or rewrite them without asking Anuj first.
- Each entry lists the source files Claude changed (mostly under `_tools/`). If you also need to edit one of
  those files, pull the latest `main` first so you start from Claude's version.
- "Don't touch" notes in an entry mean exactly that: leave those parts alone and tell Anuj if they look wrong.
- Claude always pulls and rebases on the latest `main` before pushing, keeps every existing URL, rebuilds
  with `python3 _tools/build.py` and runs the checks before publishing.
- Anything that needs Aanchal's own words or photos is left as a clearly marked placeholder, listed in the
  entry under "Waiting on Aanchal". Please don't fill those in yourself.
- Signup forms: on Dec 19, 2026 Anuj chose to keep the current "email me to subscribe" links. Don't add an email tool or form unless he asks.

Newest entries go at the top.

---

## 2027-01-01 (4:05 PM): Italics, accented letters and buttons in Poppins

- Words in italics showed in a plain font on a first visit. `write()` in `_tools/build.py` now preloads the italic file, and the accented-letter files, on the pages that use them. Writers don't need to do anything.
- Buttons made with `<button class="btn">` (Print recipe, Keep screen on, Show it here) used the browser's Arial. `.btn` in `assets/site.css` now uses the site's font.

## 2027-01-01 (3:50 PM): Winter boots page off Amazon, and Poppins hosted here

Anuj said yes to both.

- **Winter boots page** (`_tools/picks.py`, picks part of `_tools/build.py`): the 12 Amazon links and 4 Amazon photos are gone. Buttons go to the makers' own pages, with no affiliate tag and no "sponsored" label. Three free photos (one Commons, two Unsplash) are in their place, and each caption says it isn't one of the picks. A picks page now needs `image`, `image_alt`, `image_size` and `credit`, and each product needs `link_label` and `link_note`. New `photos` field for pictures further down.
- **Font** (`assets/fonts/`, top of `assets/site.css`, `head()` in `_tools/build.py`): Poppins 400, 500, 600 and 400 italic load from our own site, and the first three are preloaded, so first visits get them. Google Fonts is gone from every page. Same design. Licence: `assets/fonts/OFL.txt`.
- **Privacy and disclosure** (`_tools/legal_pages.py`): Google Fonts and Amazon came out of the lists, and picks links are described as going to the makers.
- **Check** (`_tools/check_site.py`): fails if a page loads Google Fonts, or uses an Amazon short link or Amazon photo.

Don't touch: don't add a fonts.googleapis.com link or an Amazon link or photo.

## 2027-01-01 (3:30 PM): New footer on every page

Anuj: "footer design looks sloppy", then "Put it live" after seeing the pictures.

- **Columns:** News, Things to do + Entertainment, For moms, B.C. directories, in the same words as the top menu. Each label fits on one line.
- **Top row:** the name, Work with me, Contact, and Instagram, YouTube and Threads as icons (each with a name for screen readers).
- **Bottom strip:** copyright and the legal links, with "Cookie choices" (`data-cookie-choices`, `assets/consent.js` opens the bar).
- **Top edge:** a small drawing of the North Shore mountains, made in code, no image file.
- Links underline on hover or keyboard focus only. To change the links, edit `FOOT` and `FOOT_LEGAL` in `build.py` only. Keep labels short.
- `assets/track.js`: footer clicks are still counted as "footer" although the links now sit in a `<nav>`.
- **Files:** `_tools/build.py`, `assets/site.css`, `assets/track.js`, `SITE-RULES.md`, and every page rebuilt.

## 2027-01-01 (3:30 PM): Cookie bar, tracking off until Accept, and the line about AI tools

Anuj: "do we cookie concent?", then "Add both" (the bar, and a line on How we report saying AI tools help prepare our stories).

- **New `assets/consent.js`,** on every page through `head()` in `build.py`. It shows a small bar at the bottom ("No thanks" and "Accept", same look).
  Google Tag Manager, Google Analytics and AdSense load only after Accept. No answer counts as no. The answer is kept for 12 months.
- **Changing it:** "Cookie choices" in the footer, and a button on `/privacy/#cookies`. Switching to No thanks turns Analytics off at once, deletes
  Google's cookies for this site and reloads the page. Cookies left from before today are deleted too, for anyone who hasn't accepted.
- **Instagram and YouTube:** they load by themselves only after Accept. Until then a post shows its link and a "Show it here" button, and a video a "Play the video" button.
- **AdSense:** the ad code is out of the page source. Google can still tell the site is ours from `ads.txt` and a `google-adsense-account` tag, which load nothing.
  (Google lists both as ways to connect a site: support.google.com/adsense/answer/12169212.)
- **Cloudflare:** it sits in front of the site and adds its own cookie-free page count (`static.cloudflareinsights.com`) to every page, outside this repo.
  `/privacy/` says so. It can only be switched off in the Cloudflare account.
- **Expect lower numbers in Google Analytics from today:** people who say no or ignore the bar aren't counted. Search Console isn't affected.
- **`/privacy/`, `/disclosure/`, How we report** match this. How we report now says AI tools help research and write the stories.
- **`check_site.py`** fails if any page loads a tracker, ad code or embed by itself, or loses the bar or the footer button. `SITE-RULES.md` has the rule.
- Files: `assets/consent.js`, `assets/site.css`, `_tools/build.py`, `_tools/blog_extra.py`, `_tools/legal_pages.py`, `_tools/news_extra.py`, `_tools/check_site.py`.

## 2027-01-01 (3:15 PM): New top menu, Anuj's own five groups

Anuj gave the structure: "News, Entertainment, Things to do, For Moms: Recipes, Blog, About me, BC directories: School, daycare, walk in clinics",
then "did not update the header yet?"

- **On every page:** News (All news, Recalls, Money and benefits, Schools and child care, Health and safety, Work and leave), Entertainment, Things to do,
  For moms (Recipes, Blog, About me), B.C. directories (Schools, Kindergarten, Daycares, Walk-in clinics) and the Follow me button.
- **The Find menu is gone;** B.C. directories holds its four tools. **Work with me** is in the footer and on `/about/` only.
- **Lit-up item:** a story lights up its own topic, a school page lights up Schools, and so on (`_menu_here()` in `build.py`, filled in by `write()`).
- **Computers:** hover, click or keyboard; one list open at a time; Escape closes. One line from 901 px. **Phones:** tap a name to open its list; yours starts open.
- To change the menu, edit `NAV` in `build.py` only. Every address must be a real page with something on it.
- **Files:** `build.py`, `assets/site.css`, `check_site.py`, `SITE-RULES.md`, and every page rebuilt.

## 2027-01-01 (3:10 PM): No longer an Amazon Associate, and the email lives on the Contact page

Anuj: "As an Amazon Associate I earn from qualifying purchases. - no longer needed. we arnt an associate anymore" and, about the email in the
footer: "why is the email outside - should be inside contact".

- **Amazon:** the Associate line is gone from every footer, and every other claim with it: the boots picks page, the "Has Amazon affiliate links"
  note on the home page, `/disclosure/`, How we report and `llms.txt`. `check_site.py` now fails if a page says it again.
- **Not changed yet, waiting on Anuj:** the 12 links and 4 Amazon-hosted photos on `/news/best-toddler-winter-boots-canada/`. Add no new ones.
- **Still true and kept:** the Epicure code and the Loulou Lollipop link on `/brands/` are affiliate ones, and say so.
- **Email:** taken out of the footer's About column. `/contact/` now opens with it. The legal pages keep it, because people need it there.
- Files: `_tools/build.py`, `_tools/legal_pages.py`, `_tools/news_extra.py`, `_tools/news_hub.py`, `_tools/picks.py`, `_tools/check_site.py`, `assets/site.css`.

## 2027-01-01 (2:30 PM): Terms of use, and the small print made true

Anuj: "Whatever is needed to protect us, and link it at the bottom."

- **New page `/terms/`:** information not advice, check listings before relying on them, what people may reuse, no bulk copying, takedown steps,
  no guarantees, limits on liability, B.C. law. In the sitemap. No lawyer has reviewed it; never write that one has.
- **`/privacy/` rewritten** from what the code really loads: Tag Manager and Analytics on every page, AdSense code on home, news and school pages,
  the B.C. address lookup, map tiles, fonts, outside photos, YouTube, Instagram, weather, what stays in the browser, children, storage outside
  Canada, how to see or delete your information, and who to complain to. **If a page starts loading something new, update this page too.**
- **`/disclosure/` corrected:** it said both "I only share products I've actually used" and that some picks were never tested.
- **`/news/how-we-report/` corrected:** it called every story a summary of other outlets. It now covers our own reporting, photos, corrections
  (`#corrections`) and what to do if a story is about you.
- **The line at the end of every news story** no longer says "a summary in my own words". It points to the sources above it and to corrections.
- **Footer, The small print:** Terms of use, Privacy policy, Disclosure, How we report and corrections. Nothing else in the footer, menu or design changed.
- "Last updated" is now a typed date, so it no longer changes on every build. Move it when the words change.
- **Files:** `legal_pages.py` (new), `build.py`, `news_extra.py`, `check_site.py` (pages must exist), `SITE-RULES.md`, and every page rebuilt for the footer.

## 2027-01-01 (2 PM): The home page opens on the top story

Anuj, on the Schools, Kindergarten, Daycares, Doctors row: "why do we need this on top". He said yes to moving it below Latest.

- **The finder row moved** from above the top story to below Latest: right under "Older stories" on a phone, under the Latest and Things to do columns on a computer.
  Same four links, same look. The small title line (date, city, weather) now sits straight above the top story.
- On a quiet day, when the top story has dropped out, the row stays below Latest on phones too.
- The menu is unchanged; Anuj is choosing it separately.
- **Files:** `news_hub.py` (`page_one`, `find_row`, `HUB_CSS`), `news_extra.py`, and the rebuilt home page.

## 2027-01-01 (afternoon): Entertainment is the seventh news topic

Anuj: "Do addition of 3 stories in the entertainment section" and "This is the entertainment section journalist". There was no such section.

- **New page `/news/entertainment/`**, made like the other topic pages, with its own button (pink dot) after Things to do wherever the topic buttons show.
  Seven buttons no longer fit one line on a computer, so on topic pages they wrap there, as on the home page. Phones still swipe.
- **Four stories moved to it:** Kareena Kapoor Khan, Shah Rukh Khan, Kevin Hart (all were Things to do) and Shaq and Akshay Kumar (was Money and benefits).
  Only `topic` changed: same addresses, dates and words. They no longer fill the Things to do row on the home page.
- **Top story:** the today-or-yesterday rule is unchanged. An Entertainment story with a `fact` doesn't lead by itself, like an outing; `"top_story": True` still can.
- **Files:** `build.py`, `check_site.py` (allowed topic, page must exist), `news_extra.py`, `news_hub.py` (its colour is in `ENT_CSS`, not site.css), `news.py`, `SITE-RULES.md`, `news_checklist.md`.

## 2027-01-01: The news page is the home page, and the old home page is Aanchal's page

Anuj, Dec 30: "news page can become our home page, and the home page right now as it is can become about me or about Aanchal". Jan 1: "Did we push
the news page as home page yet?"

- **Home page (`/`):** the news page he approved on Dec 29, unchanged from the top story down. Three additions: "News for B.C. parents" is now one
  small line (still the page's H1), a row of the four finders sits between it and the top story, and a short line about Aanchal with links to her
  page and Work with me sits above the Sunday brief. The top-story rule (today or yesterday only) and its site check now run on `/`.
- **`/news/`** sends people to `/` at once (refresh plus canonical link, the closest to a permanent move that GitHub Pages allows). Keep that file.
  Stories, topic pages and `/news/page/N/` keep their addresses. Menu, footer, 404, breadcrumbs, sitemap and llms.txt point to `/`.
  `write()` in `build.py` turns any link to `/news/` in a story into a link to `/`.
- **`/about/`** is the old home page (`home_story.py`, now `about_page.py`) joined with the old About page: nothing told twice, no new facts.
  The Start here strip and the school band left it, because the finders are on the home page. ProfilePage markup; the WebSite markup stays on `/`.
- **Files:** `build.py`, `news_extra.py`, `news_hub.py`, `about_page.py`, `check_site.py`, `qa.py` (skips "moved" pages), `assets/site.css`.

## 2026-12-30: No old story at the top of the news page

Anuj: "It cannot be stale news on top... if you want it on top, do another follow up story. Dont show stale content on top. Msn or yahoo
will never do that." Then: "the today's headlines should show up here."

- **Why it happened:** the Dec 22 TransLink story had a `lead_on` pin for Dec 30 and 31. `lead_on` is gone; the site check fails if it comes back.
- **The top story (`pick_lead` in `_tools/news_hub.py`):** must have been published today, else yesterday, Vancouver time. Within the day:
  a story marked `"top_story": True`, else the newest one with a `fact` that isn't an outing, else the newest.
- **Quiet days:** the page is a plain file, so a small script (`LEAD_GUARD`) checks the date in the reader's browser. Once the top story is
  older than yesterday it moves down into Latest and Dates to know takes the top. A build on such a day does the same.
- **Today's headlines:** Latest now lists everything published today, newest first (recalls, outings and today's recipes too), before anything
  older. On phones Latest comes straight after the top story, then Dates to know, the recall band and Things to do; the topic buttons sit
  under the headlines. The wide-screen order is unchanged.
- **Site check:** fails on a top story older than yesterday, on `lead_on`, and when `published` and `date` are different days.
- **Also:** two Christmas-headline stories are off the Things to do row, and the home page's TransLink link moved from first to last in Start here.
  The TransLink page itself is unchanged.

## 2026-12-26: School posts from parents' searches (Anuj: "Publish both", Dec 26)

Anuj: "There are some good ones like best BC school districts and areas to live in with best schools. I think we should do some blogs on
those and then link them back to our school search school section."

- **Two new blog posts** in `_tools/blog_schools.py` (added to `POSTS` at the end of `content.py`):
  `/blog/best-areas-to-live-metro-vancouver-elementary-schools/` and `/blog/best-vancouver-neighbourhoods-elementary-schools/`.
  The tables are built from our FSA data through `_tools/school_areas.py`. No first-person experience is claimed for Aanchal.
- **"Best school districts"** already had a page (`/news/best-school-districts-bc-2026-ranked-fsa/`), so it was improved, not repeated:
  graduation rates beside test scores for 11 Metro Vancouver districts, a chart, one more FAQ, a shorter title that fits in search results, and links to the two posts. Same address.
- **Figures typed in by hand, with their dates, in `school_areas.py`:** benchmark home prices (November 2026), six-year completion rates (2024/25),
  Vancouver kindergarten placements (March 16, 2026). Change the date when you change a figure.
- **Maps and charts:** our own, in `images/schools/`, drawn by `_tools/school_post_images.py`. Run it by hand after a data refresh.
- **Links back:** the schools hub, 15 Metro Vancouver city pages and the 22 Vancouver neighbourhood pages link to the posts.
- **Also fixed:** the `-08:00` times in the December 25 weekend guide that had failed the Site check since that morning.

## 2026-12-23 (night): TransLink holiday story rebuilt, with its own graphic

Anuj: "Put a nice graphic. This is catching a lot of traction. See which links on top. Make it better than those. Get it on top."

- **`_tools/news.py`**, story `translink-holiday-service-christmas-new-years-eve-2026`: rewritten. Times now come from TransLink's live
  holiday service page (the Dec 17 release had three different New Year's Eve last trains). Added Dec 28, first and last trains for every
  day, elevator closures for strollers and fares for kids. A dated correction note is at the bottom.
- **New optional story fields** (`build.py`, `news_hub.py`): `answer` (short box above the photo), `image_size` (width, height),
  a size on an `img` block, and `lead_on` (dates on which a story leads the news hub; after them the newest story leads again).
  Writers should not use `lead_on` unless Anuj asks.
- **Images:** `images/news/` (our own drawings, no TransLink logo or map). The script that draws them is in the project files,
  `translink-holiday-graphic/make_graphic.py`.
- **Links to it:** home page "Start here" (gone after Jan 1), This week, the Christmas markets guide FAQ, and five holiday outing stories.
- **After Jan 1, 2027:** the story shows "This ended" by itself. Don't change its address.

## 2026-12-22 (morning): News hub lead is always the newest story; QA no longer blocks news on other pages

Anuj, 7:24 AM: "Headlines are 3 days old." The hub's lead was pinned by the `lead` slug in `news_this_week.json`
(a Dec 19 story), and Mikey's Dec 22 work was held again as a DRAFT because `qa.py` failed on the new kindergarten pages.

- **`_tools/news_hub.py`:** the lead is always the newest story. The `lead` pin is no longer used.
- **`assets/site.css`:** `body{overflow-wrap:break-word}`, so long web addresses and words wrap on phones (fixed every
  kindergarten district page and the kindergarten guide table).
- **`_tools/qa.py`:** with no pages given it now checks only the pages your uncommitted build changed (`--all` for the
  whole site), so a design problem elsewhere can't hold a writer's work. Anything inside a box that scrolls sideways on
  purpose (`overflow-x:auto` or `scroll`) is skipped.

---

## 2026-12-22: Doctors finder: no thin pages (Anuj: "make sure not to leave it thin")

- **City pages:** each now opens a "at a glance" section worked out from that city's own clinic listings: how many take
  walk-ins (named), earliest and latest hours, weekend and evening clinics (named), "line up early" clinics, languages,
  wheelchair access, the closest children's emergency, and nearby emergency departments without 24-hour hours. Then a
  table of every clinic's usual weekday, Saturday and Sunday hours; a "Your health authority" section (from the
  emergency departments that serve the city, with the authority's own site); and city-specific FAQ answers that name
  the clinics (weekends, walk-ins without appointment, closest hospital emergency).
- **Page rule:** a city page needs 4+ clinics, or 3+ and its own emergency department. West Vancouver and West Kelowna
  (3 clinics, no emergency department) no longer have pages; their clinics stay in the map and the hub's by-city list.
- **Hospital names:** emergency departments now carry their hospital's name from HealthLink BC's open "Hospitals in BC"
  file (OGL-BC), matched on HealthLink's own location number or the same address (78 of 102). Small health centres
  without a name there show as "<town> emergency (health centre)". The weekly workflow downloads the hospitals file too.
- **Hub:** new "Where the clinics are" table by health authority (clinics, walk-ins, Sunday hours, emergency departments).

## 2026-12-22: Daycare city pages: real local substance on every page

- Anuj's rule for today: nothing thin. Each of the 50 /childcare/<city>/ pages now adds, from B.C.'s files only: "Daycare in <city> at a glance" (counts by type, share of B.C. listings, fee reduction % vs B.C., $10 a Day centres and their licensed spaces by age, ages named in listings, which health authority inspects there with its inspection site), "Where the daycares are" (centres and home daycares by postal area, up to 12 rows), "How to get a daycare spot in <city>" (waitlist facts, the $10 a Day centres with the most under-3 spaces, fee reduction count) above the five steps, 2 or 3 extra city-specific FAQs (also in FAQPage markup), a link to the city's own kindergarten registration district page, and "Nearby" cities picked by distance instead of a fixed list.
- /childcare/10-a-day-centres/: new "$10 a Day in B.C. at a glance" (spaces by age, communities with the most under-3 spaces, who runs the centres).
- Smallest city page is now about 1,500 words of real listings and facts, so no page was set to noindex.
- Files: _tools/childcare.py (city_local, kg_page, nearby, ten_glance), assets/childcare.css (.cc-areas).

## 2026-12-22: Doctors and walk-in clinic finder (/doctors/)

Anuj asked for a B.C. directory of family doctors and walk-in clinics, linked from the footer and the header menu.

- **New pages:** `/doctors/` (hub: photo hero, 9-1-1 / 8-1-1 box, "Need a doctor today?" and "No family doctor?" cards,
  map finder with address search, "Use my location", city and name search, filters for walk in, book same day, phone or
  video, open now, weekends, evenings, wheelchair access and language, emergency departments on the map, Health Connect
  Registry card, an honest "accepting new patients?" box, other ways to get care today, steps, city cards, every clinic by
  city, FAQ), 16 city pages `/doctors/<city>/` (cities with 3+ clinics; each lists every clinic with usual hours and the 3
  nearest emergency departments, and links to that city's daycare and school pages) and `/doctors/emergency-departments/`
  (all 102, by health authority, with hours). FAQPage, ItemList (MedicalClinic) and BreadcrumbList markup. All in the sitemap.
- **Data:** `data/doctors.json` from HealthLink BC's open "Walk-in Clinics in BC" (172) and "Emergency Rooms in BC" (102),
  Open Government Licence - British Columbia, made by `_tools/doctors_refresh.py`. Weekly refresh:
  `.github/workflows/doctors-refresh.yml` (Mondays 13:41 UTC, pushes only if the site check passes; stops if a file looks broken).
- **On purpose, not here:** "accepting new patients" (no official public list since the College stopped showing it in 2018;
  Pathways' terms forbid reuse), wait times, ratings, reviews. Urgent and primary care centres are linked to HealthLink BC,
  not listed: that file is "Access Only" (no reuse without written permission). Never add any of these without Anuj and a
  source whose licence allows it.
- **Menu and links:** "Doctors and clinics" turned on in `FIND` in `build.py` (header Find menu and footer Find column);
  about page and 404 lists; daycare city pages link their city's clinic page (`_tools/childcare.py`, `city_page` links).
- **Files:** `_tools/doctors.py`, `_tools/doctors_refresh.py`, `assets/doctors.js`, `assets/doctors.css` (loads after
  `assets/childcare.css`, whose card styles it reuses), `data/doctors*.json`, workflow above, `site-qa.yml` now checks
  `/doctors/` and `/doctors/surrey/`, SITE-RULES.md.
- **Photo:** "Doctor uses a stethoscope to examine a young patient", U.S. Department of Defense, public domain, via Wikimedia Commons.

## 2026-12-22: Daycare finder: address first, like the schools hub

- /childcare/ and every city page now open with "Your home or work address" and a "Find daycare" button, then "Use my location" and "Search by name", one line on what you'll get, and city chips. The map, city dropdown, name box and filter chips fold behind "See all daycares and filters".
- After an address: one answer panel with up to 8 nearest daycares (within 5 km, or 25 km if fewer than 3): $10 a Day first (up to 3), then centres, then up to 2 home daycares (area only, rough distance). Each row shows type, $10 a Day / Fee reduction, ages if known, distance, phone and the health authority's inspection link. Then a note on unmapped $10 a Day centres in that city, a "How to get a spot" box, and "See all daycares on a map" (map and list within 10 km of the address). Desktop shows a small map beside the answer.
- Shorter hero photo so the address box shows without scrolling; hub heading "Find a daycare near home". City pages: stats moved below the finder.
- Files: _tools/childcare.py (tool_html, hub, city_page), assets/childcare.js (rewritten), assets/childcare.css.

## 2026-12-22: "Find" dropdown in the header for the finder tools

Anuj: the header should hold the finder tools in one dropdown, so it can take more as they're added, with footer links too.

- **Header:** the first menu item is now **Find**, a dropdown with School rankings (`/schools/`), Kindergarten registration
  (`/schools/kindergarten-registration/`) and Daycares (`/childcare/`), each with a small icon and a one-line description.
  "Schools" and "Child care" are no longer separate top-level items. News, Recipes, Blog, About, Work with me and
  Follow me are unchanged.
  - Desktop: opens on click or tap, by keyboard (Enter or Space on Find, Tab through the items, Escape closes and returns
    focus), and on mouse hover. A click outside or tabbing away closes it. "Find" is underlined on any page inside it.
  - Phones: inside the Menu, the three tools show as an open list under "Find"; tapping Find folds them. The phone menu
    now scrolls if it is taller than the screen.
  - Without JavaScript: hover and keyboard focus still open it.
- **Footer:** new **Find** column with the same links (it reads the same list). The Read column no longer repeats schools
  and child care. Five columns on desktop, four plus the name row on tablets, two on phones.
- **Adding a tool (for example Doctors and clinics):** uncomment or add one line in `FIND` near the top of
  `_tools/build.py`: `("Doctors and clinics", "/doctors/", "Family doctors taking patients, walk-in clinics", "doctor"),`.
  It then shows in the header dropdown and the footer on the next build. Icons ready: `school`, `calendar`, `home`, `doctor`.
  The highlighted item follows the page's real address (`_find_mark()` in `write()`), so pages that pass only their section
  to `header()` still mark the right one.
  Only add it once the page is live, so the menu never links to a missing page.
- **Files:** `_tools/build.py` (`FIND`, `NAV`, `header()`, `footer()`, small inline menu script), `assets/site.css`
  (dropdown styles at the end, footer grid), and every rebuilt page (header and footer only).

---

## 2026-12-22: IndexNow pings Bing when pages publish

- **Why:** Anuj asked to add the site to Bing Webmaster Tools, since ChatGPT and Copilot search draw on Bing. IndexNow
  tells Bing (and Yandex, Seznam, Naver) about a new or changed page right away instead of waiting for a crawl.
- **What:** `a3d41164369bc0008949968f8b3f1e9d.txt` at the site root is the IndexNow key file (search engines read it to
  confirm the pings come from this site; keep it, and keep its name and content). `_tools/indexnow.py` maps changed
  `.html` files to page addresses and sends them. `.github/workflows/indexnow.yml` runs it after every GitHub Pages
  deploy, plus an hourly backstop, and sends everything changed since the last successful run, so nothing is missed.
  Manual run: Actions > IndexNow > Run workflow, with an optional single page address.
- **Nobody needs to do anything:** Mikey, the Publisher and the held-work workflow publish as before; the pings follow.
- **Retries:** a 403 (IndexNow still checking the key) or 429 answer is tried twice more, 60 seconds apart. The very
  first send on Dec 22 failed once with 403 for this reason; the resend passed.
- **Bing Webmaster Tools:** `BingSiteAuth.xml` at the site root verifies the site for Anuj's Bing account. Keep it: Bing
  drops the verification if it goes.
- **Files:** the key file, `BingSiteAuth.xml`, `_tools/indexnow.py`, `.github/workflows/indexnow.yml`, `SITE-RULES.md` (one line).

## 2026-12-22: Kindergarten district pages made fuller (no thin pages)

Anuj: "whatever you build today, just make sure not to leave it thin."

- **More facts:** the 19 smallest districts were read again on their own websites (and their schools' pages): how and where to
  register, office phones, documents, catchment and out-of-catchment rules, busing for kindergarten, French immersion,
  StrongStart and Ready, Set, Learn, before and after school care, last year's dates. About 300 facts added, each with its page.
  North Vancouver got its full documents list. Every indexed district page now has at least 300 words of district facts.
- **"Schools at a glance" box** on each district page, from our own school data: how many public elementary schools,
  how many offer French immersion (linked), the communities served (linked), and schools that were full for 2026-27.
- **Thin pages stay out of search:** a district page with under 150 words of district facts (`THIN_WORDS` in
  `kindergarten_hub.py`) is built with `noindex, follow` and left out of the sitemap and the hub's ItemList. Today that is only
  Qualicum (SD69), whose website could not be read. It goes back in by itself once its facts are added.
- Checked for near-copies: no two district pages share more than about a third of their wording.

## 2026-12-22: Kindergarten registration hub (every B.C. school district)

Anuj: "Start on both" (kindergarten hub and childcare finder; the childcare finder is a separate job).

- **New pages:** `/schools/kindergarten-registration/` (hub: photo hero, "Coming up next" date cards, find-your-district
  search, district cards by region with each district's main date and a status badge, how it works, FAQ, reminder box)
  and one page per district, 60 in all, at `/schools/kindergarten-registration/<name>-sd<number>/` (status box, key dates
  as a calendar timeline with last year's dates marked "Last year", who can register, how to register, what to bring,
  catchment and locator link, French immersion and programs of choice, every public elementary school in the district
  linked, FAQ, sources). Article, FAQPage, ItemList and BreadcrumbList markup. All in the sitemap.
- **Data:** `_tools/kindergarten_districts.json`, read on Dec 22, 2026 from each district's own website (and gov.bc.ca).
  Every fact keeps the exact page it came from. 31 districts had 2027-28 dates posted; the rest are listed in
  `_tools/kindergarten_refresh.md` for the January refresh. Never add a date the district's own page doesn't give.
- **Code:** `_tools/kindergarten_hub.py` (new; page CSS and a small script are inline, so `assets/` is unchanged). Called from
  `schools_page.py` after the guides. Dates that have passed fade or drop off in the reader's browser, and a step that is
  open today shows "Open now".
- **Links in:** schools hub task card and guide list, the kindergarten guide (top link + district names in its table),
  both kindergarten news stories (an update line), and every public school page (its kindergarten box now links to its
  district's page; districts without dates in `REG` get a short box with the link). `BASE_MOD` moved to 2026-12-22.
- **Corrections:** Coquitlam kindergarten registration is February 2 to 5, 2027 (was February 1 to 4) and Burnaby has
  not posted an exact February day (was "February 1"), in `REG`, `NEXTREG`, the schools FAQ and both news stories.
- **Not in the main menu:** the menu stays as it is; the hub is linked from the schools section instead.
- **Photos:** the Wikimedia Commons photos the news hub already uses for kindergarten stories, credited on each page.

## 2026-12-22: Childcare finder: working inspection links, "daycare" first in titles

- **Inspection links:** the province's file still carries old links (inspections.vcha.ca no longer answers). `AUTHORITY` in
  `_tools/childcare_refresh.py` now maps every listing to its health authority's current inspection site (checked by hand
  Dec 22: inspections.vch.ca, healthspace.ca/fha/childcare, Island Health on inspections.myhealthdepartment.com,
  hedgehogportal.interiorhealth.ca, healthspace.ca NHA). Listings with no link get the authority the rest of their city uses
  (only where 80%+ of the city agrees). Unknown links are dropped, never shown dead. The weekly refresh uses the same map.
- **Titles:** "daycare" first in page titles and headings ("Daycare finder for B.C.", "Daycares in Surrey", "$10 a Day daycares
  in B.C."), Anuj's yes on Dec 22. "Child care" stays in the official details; URLs unchanged.

---

## 2026-12-22: B.C. childcare finder (/childcare/)

Anuj asked for the next big traffic driver after schools ("Start on both": a childcare finder and a kindergarten hub,
built by two separate threads). This entry is the childcare finder.

- **New pages:** `/childcare/` (photo hero, address search, map, filters, city chips, how-to steps, FAQ), 50 city pages
  (`/childcare/<city>/`, every city with 15+ listings) and `/childcare/10-a-day-centres/` (the province's full $10 a Day list by city).
- **Data:** B.C. Child Care Map Data (`childcare_locations.csv`, Open Government Licence - British Columbia) and the
  gov.bc.ca $10 a Day ChildCareBC centres list (names, operator type, licensed spaces). `_tools/childcare_refresh.py` makes
  `data/childcare.json`; `_tools/childcare.py` builds the pages and `data/childcare-finder.json` for the map.
- **Refresh:** `.github/workflows/childcare-refresh.yml`, Mondays 6:23 AM Vancouver: download, rebuild, site check, push on PASS.
  A download with fewer than 3,000 listings stops the refresh and keeps the old data.
- **On purpose:** no fees, open spaces, waitlists, ratings or reviews (the files don't have them; the vacancy flags in the
  CSV are old self-reports, left out). Licensed family child care runs in the provider's home, so it never shows a street
  address, only the first 3 postal characters, and its map dot is rounded to about 1 km. No page per provider (5,700 thin,
  near-identical pages, half of them about homes). Duplicates flagged in the source are dropped.
- **$10 a Day:** only 16 of the 364 centres on the province's list are in the map data, so the rest show as a list with
  their licensed spaces, not on the map. The "$10 a Day" filter shows both.
- **Ages:** most listings don't say which ages they take. Ages come from the listing's own service flags, the $10 a Day
  spaces, or the centre's own name ("Preschool", "Out of School Care"). The page says so.
- **Links:** menu ("Child care", after Schools), footer, home Start here and schools band, llms-style "On this site" line,
  schools city pages link to the matching childcare city page (`childcare_link()` in `schools_page.py`), and back.
- **Site QA:** `/childcare/` and `/childcare/vancouver/` added to the Site QA workflow pages.
- **Files:** `_tools/childcare.py`, `_tools/childcare_refresh.py` (new), `assets/childcare.js`, `assets/childcare.css` (new),
  `data/childcare.json`, `data/childcare-finder.json` (new), `_tools/build.py` (NAV, footer, wiring, sitemap),
  `_tools/home_story.py`, `_tools/schools_page.py` (one link), `assets/site.css` (Start here grid fits 5 tiles),
  `.github/workflows/childcare-refresh.yml`, `.github/workflows/site-qa.yml`, `SITE-RULES.md`.
- **Hero photo:** Shixart1985, CC BY 2.0, via Wikimedia Commons (credit on the photo).

---

## 2026-12-22: News publishing made automatic and alarmed

Anuj: "Make sure this workflow is automated ... we need to be the first one to report news." Rules are in
SITE-RULES.md, "Keeping news going out every day".

- **`.github/workflows/publish-held.yml`:** Mikey pushes `held/YYYY-MM-DD`; the workflow runs `apply_held.py` on the
  branch's changes, pushes to `main`, deletes the branch and starts the pins and site check runs. If it can't publish,
  it opens "Held work not published: held/..." and keeps the branch.
- **`.github/workflows/news-alert.yml` + `_tools/news_freshness.py`:** hourly; opens "No new news in 24 hours" when the
  newest story's `published` time is over 24 hours old, closes it when news is live again.
- **`.github/workflows/site-qa.yml`:** `qa.py` on 11 main pages (home, about, news hub, newest story, blog hub, newest
  post, recipes hub, newest recipe, schools, contact, newsletter) after design pushes and daily at 6:41 AM Vancouver.
  Opens or closes "Site QA failed".
- **`_tools/apply_held.py`:** work that is already live (published from a branch, or under another doc name) is
  recorded and reported "Already live" instead of failing, so the Publisher never stops on it.
- Known, not fixed: the kindergarten registration guide's district table is wider than a 360 px phone
  (`/schools/guides/kindergarten-registration-bc/`).

---

## 2026-12-22: Footer fixed on phones (it was holding every news post)

Anuj asked why no news had gone out for two days. The Dec 20 footer (4 columns, 2 on phones) ran past the screen on
phones: the email address can't wrap, so it stretched both phone columns. `qa.py` failed on every page, so Mikey
marked his Dec 21 work as a draft and nothing was published.

- **`assets/site.css`:** on phones the footer columns are `repeat(2,minmax(0,1fr))` with a smaller gap, footer
  columns get `min-width:0`, and the email link wraps (`overflow-wrap:anywhere`). Desktop is unchanged.
- **`_tools/qa.py`:** two false alarms removed. The news hub swipe rows (`.nh-row`) and topic chips (`.nchips`) scroll
  sideways on purpose, so they are skipped like the other scrollers; the link check no longer reads links out of
  inline `<script>` code (the blog search template `/blog/'+p.s+'/` was flagged as a broken link).
- **News hub:** the tag and time line on the photo tiles (`.nh-meta`) now wraps, so "Recalls · Yesterday" fits the narrow phone tiles.
- Published Mikey's held Dec 20 and Dec 21 patches by hand with `apply_held.py` (same checks as the Publisher). The Dec 21 doc is
  still named "... DRAFT, NOT READY TO PUBLISH", so both that name and the clean name are in `published_patches.txt`.
- Checked with `qa.py` at 360, 390, 1024 and 1280 px on home, about, news, recipes, blog, schools, contact and newsletter: PASS.

---

## 2026-12-21: Click tracking on the key buttons (Google Tag Manager events)

Anuj asked to see which buttons people actually click ("Set up click tracking").

- **What changed:** new `assets/track.js`, loaded with `defer` on every page from `head()` in `_tools/build.py`
  (one line plus a `TRKV` cache-busting hash). Nothing on any page looks or behaves differently.
- **What it sends:** one Tag Manager event per click, pushed to `dataLayer`:
  `{event: "cta_click", cta_name, cta_location, cta_detail, link_url, page_path}`. It never sends what a reader typed
  (no addresses, no search words), and mailto links are sent as just `mailto`.
- **cta_name values:** `instagram_follow`, `instagram_reel`, `email_signup` (Subscribe, Sunday brief, kindergarten
  reminders), `collab_email`, `email_aanchal`, `work_with_me`, `free_guide_download`, `find_my_schools` (home button),
  `start_here` (blog Start here list), `school_address_search`, `school_name_search`, `school_near_me`,
  `school_city_pick`, `school_filter`, `school_map`, `school_add_to_compare`, `school_compare`, `recipe_filter`,
  `weather_city_pick`.
- **How it reaches Google Analytics:** Tag Manager container GTM-WCXZNB4X needs a Custom Event trigger on `cta_click`
  and a GA4 Event tag that sends `cta_click` with those fields. That part lives in Tag Manager, not in this repo.
- **To track a new button:** add a rule in `assets/track.js` (match by id, class or link). Keep it free of anything
  the reader typed. Don't rename existing `cta_name` values: reports group by them.
- The 5 pages without Tag Manager are instant redirect pages (old shop, deals and moved posts). They stay without it,
  so a redirect isn't counted as a visit.

---

## 2026-12-21: Weather strip on the news page (/news/)

Anuj asked for weather on the news page "like news channels have", and chose "Just weather" (no news feeds row).

- **What it shows:** a compact strip under the page title on /news/ (page 1 only): current temperature and conditions,
  the next two forecast periods (for example Tonight and Monday) with high or low, and any active Environment Canada
  warning, watch or advisory as a coloured banner on top with a "What it means" link. A city picker covers 30 B.C. places
  (Metro Vancouver, Fraser Valley and Sea to Sky, Vancouver Island, Interior and North). Default Vancouver; the pick is
  remembered in the reader's browser. Credit line: "Source: Environment and Climate Change Canada", linked to the city's
  weather.gc.ca page.
- **Data:** Environment and Climate Change Canada's free City Page Weather service (MSC GeoMet, api.weather.gc.ca,
  collection `citypageweather-realtime`), read live in the reader's browser. No key, no account, no cost. The script picks
  the nearest Environment Canada city page to the chosen place, so a place without its own page (Burnaby, Delta) shows
  "forecast for <nearest city>". Results are cached in the browser for 20 minutes. Environment Canada labels this service
  experimental, so field names could change: the script reads fields defensively.
- **If it can't load:** the strip shows "Weather didn't load" with a link to weather.gc.ca and keeps the picker. Without
  JavaScript nothing shows.
- Files: `_tools/news_weather.py` (new: the empty box + script tag), `assets/weather.js` (new), `_tools/news_extra.py`
  (one import and one insert in `hub_pages`), `assets/site.css` (new block at the end: "Weather strip on /news/").
- **Don't touch:** the credit line. Add or move places only in `CITIES` in `assets/weather.js`.

---

## 2026-12-21: Vancouver time offsets fixed, news sitemap checked

- **Why:** Anuj asked for correct story times and a news sitemap that keeps itself current for Google News.
- **Time offsets:** B.C. is on Pacific time, UTC-7, all year since Nov 1, 2026, so `-07:00` is right in winter too.
  62 times still said `-08:00` (the old winter offset). All now say `-07:00` with the same clock time: 28 in `news.py`,
  4 in `news_specials.py`, 16 in `content.py` (blog posts), 12 event times in the two weekend guides, and the examples in
  `check_site.py` and this file's rules. `TZ` in `build.py` was already `-07:00`.
- **News sitemap:** `build.py` already remade `news-sitemap.xml` on every build. It now also sorts newest first, caps at
  1,000 and leaves out any story with a future time. Every publish (Publisher, Sunday workflow, Claude) refreshes it.
- **Site check (`check_site.py`):** fails on any `-08:00` time dated on or after March 8, 2026 (in story fields, JSON-LD,
  meta times, `<time>` tags and both sitemaps), and checks every news sitemap entry has a built NewsArticle page with a
  matching date, at most 1,000 entries.
- **Rules:** new "Times and dates" and "News sitemap" sections in `SITE-RULES.md`.
- **Files:** `_tools/build.py`, `_tools/check_site.py`, `_tools/news.py`, `_tools/news_specials.py`, `_tools/content.py`,
  `_tools/guide_weekend_20261211.py`, `_tools/guide_weekend_20261218.py`, `SITE-RULES.md`, plus the rebuilt pages.
- **Ray and Mikey, please:** always write `-07:00`, never `-08:00`. Don't hand-edit `news-sitemap.xml`.

## 2026-12-21: Picture-led news hub (/news/)

Anuj asked for the news page to be "full of pictures" and easy to browse, like MSN's layout (not its page). He approved
a mockup, then "Yes, fix and build it" with three fixes: family photos instead of building shots on policy stories,
no repeated photos, and one time format plus weekend dates that update by themselves.

- **New file `_tools/news_hub.py`** builds /news/ page 1 and the photo grid on /news/page/N/. `news_extra.hub_pages()` calls it.
  Order: big lead photo story + 2 recall/health photo tiles, "This week" (icons by first word, no photos), Latest photo grid,
  Coming up dates + next Canada Child Benefit tile, Recalls to check row, This weekend with kids row, Picks, photo credits.
- **Lead story:** optional `"lead"` slug in `news_this_week.json` (Mikey can set it each week). Without it, the newest story leads.
- **No repeated photos:** a photo is used once per page. A story whose own photo is a building or a repeat uses its
  `CARD_PHOTOS` entry in `news_hub.py` (freely licensed Wikimedia photos of kids and families, credited at the bottom of
  /news/), else a coloured headline tile. Story pages keep their own photos. Use `?width=960` on new Wikimedia card photos:
  Wikimedia only makes standard thumbnail sizes, and an unusual width can fail to load.
- **Times:** each card shows "3h ago", "Yesterday", "4 days ago", then "Dec 9", worked out in the reader's browser from the
  story's `published` time (falls back to the date without JavaScript). The weekend row's "Dec 25 to 27" label and the
  next CCB date also update in the browser, and the weekend guide card hides itself once its weekend is over.
- **Weekend row:** newest weekend guide (while current) + other Things to do stories with photos. `WEEKEND_SKIP` keeps
  non-outing stories (the Washington time bill) off it.
- **CSS:** new block at the end of `assets/site.css` ("Picture-led news hub"). Also fixes the old This week box padding.
- Topic chips now carry a coloured dot per topic. Topic pages, story pages and the recall tracker are unchanged.
- **Don't touch:** `CARD_PHOTOS` credits and the credits line. Add a photo there only if it is freely licensed, with credit.
- Files: `_tools/news_hub.py` (new), `_tools/news_extra.py`, `_tools/news_this_week.json`, `assets/site.css`.

---

## 2026-12-20: 5 creator-inspired recipes, with a "yield" field and creator credit

Anuj asked for recipe pages that react to popular Canadian creators' Instagram recipe videos, in our own words and
our recipe format, crediting and linking each creator, and with real photos ("Recipe pages without any pictures don't make sense").

- **New recipes** (appended at the end of `_tools/content.py` as `RECIPES += [...]`, plus `EXTRAS.update(...)` in
  `recipe_extras.py`): jeow som steak salad and mango sago (@tiffy.cooks), Japanese egg sando (@eatingwithkirby),
  6-ingredient magic bars (@basicswithbails), Mysore masala dosa red chutney (@spicedup_by_shikha).
  Written from the drafts in the project folder (recipes-redesign/creator-batch-1). `source` is `researched`.
- **New optional recipe fields, read by `build.py`:**
  - `creator`: `{name, handle, profile, reel_date, views_note}`. The meta line reads "Inspired by @handle ·
    Researched recipe from Nurtured by Aanchal", the embed link reads "Watch @handle's video on Instagram", keywords
    name the creator, and no VideoObject is added (the video is theirs, not ours). JSON-LD author stays the site.
  - `cuisine`: sets `recipeCuisine` (default "Indian"). "Indian recipe, South Asian" keywords only for Indian or South Indian.
  - `yield`: e.g. `"16 bars"`. Fixed batch: no 2/4 servings switch, amounts shown as written, "Makes 16 bars" in
    the meta line and card, `recipeYield` "16 bars". Use it for baking and anything cut into pieces.
- **Photos:** each page uses a freely licensed Wikimedia Commons photo of the same kind of dish, credited in the
  caption with photographer and licence and "Not the creator's photo". Alt text says "photo of a similar dish".
  No screenshots or downloads of the creators' posts; their own post is shown with Instagram's embed.
- **Don't touch:** the credit lines, captions and "Inspired by" bylines. No claim that Aanchal made or tested these.
- Files: `_tools/build.py` (recipe loop), `_tools/content.py`, `_tools/recipe_extras.py`.

---

## 2026-12-20: 5 new researched recipes (batch 1) and honest recipe bylines

Anuj asked for the first batch to go live without his review ("take them live once you are done").

- **New recipes** (appended at the end of `_tools/content.py` as `RECIPES += [...]`, plus `EXTRAS.update(...)` in
  `recipe_extras.py` and `METHODS.update(...)` in `recipe_methods.py`): masoor dal, baingan bharta, ven pongal, chicken pish pash
  (adapted from The Khaki Kook Book, 1917, public domain) and lower-sugar gajar halwa. Each has `"source": "researched"`, sources
  linked in "How we checked this recipe", and no claim that Aanchal cooked or tested it. Her toddler box and note stay hidden, and
  they use title cards until she has photos. Drafts: project folder `recipes-redesign/Recipe drafts - batch 1`.
- `seo_title` on three of them keeps the browser title short; `build.py` now reads `seo_title` for recipe pages.
- **Bylines:** every recipe marked researched (25 now) shows "Researched recipe from Nurtured by Aanchal" instead of
  "By Aanchal Bathija", and its structured data names the site, not Aanchal, as author. Her own recipes are unchanged.
- `llms.txt` no longer says news is written in Aanchal's own words; it says stories sum up official announcements with sources.
- `recipe_cards.py` now also looks for Poppins in `_tools/fonts/`, so title cards look right on any machine (the first build drew
  them with a tiny fallback font; the 5 cards were redrawn). Title cards now have the alt text "...: recipe title card", not
  "(finished dish)", since they aren't photos.
- Collections: masoor dal, ven pongal and gajar halwa join Instant Pot; masoor dal and gajar halwa join freezer-friendly
  (through the new `pressure` and `freezer` fields).

---

## 2026-12-20: rest of the site (menu, 404, footer, home on phones, Work with me, About, privacy)

From the "Rest of site review" (website-designer channel), approved by Anuj ("continue working on the rest of the site redesign").

- **Menu** (`NAV` in `_tools/build.py`): Schools, News, Recipes, Blog, About, Work with me. Brands and Contact moved to the footer.
- **Footer** (`footer()` in `build.py`): columns Read (schools, news, recipes, blog, newsletter), About (About, Brands I love, Work with me,
  Contact, email) and The small print (disclosure, privacy). The news topic list left the footer (it's on the news pages).
- **404 page:** new `404.html` at the repo root (written by `build.py` after About), with the normal header and footer and links
  to schools, news, recipes, blog and home. GitHub Pages shows it for any address that doesn't exist. `check_site.py` requires it.
- **Home** (`_tools/home_story.py`): the top photo now loads as a 600 or 1000 px WebP (`images/aanchal-hero-600.webp`,
  `-1000.webp`, made from `aanchal-hero.jpg`) with width, height and high priority, and is shorter on phones so the headline shows.
  The hero no longer fades in (it waited for a script). New "Start here" row (school rankings, recalls, key dates, recipes) and the
  schools band moved up under it, pointing at `/schools/` ("Find my schools"). Stats show their real numbers (no count-up).
- **Work with me:** "monthly email" is now "Sunday newsletter"; the button opens the same filled-in brief as the Contact page.
  New `_tools/work_with_me.py` holds Aanchal's audience lines, site visitors, newsletter subscribers, photo, media kit and an
  optional rates line. Each part stays hidden until it is filled in with real figures. `llms.txt` no longer mentions a media kit.
- **Privacy:** the newsletter paragraph now matches how it works (email to join, reply "Unsubscribe" to leave, never sold).
- **About:** new "How this site is made" section (news sources, school ratings method, product picks, how to report a mistake),
  links to the main sections, ProfilePage/Person structured data, and a description that matches the home page.
- **School pages:** when a school name exists in more than one place, the title adds the city ("Hillcrest Elementary, Surrey:
  2026-27 ranking"). No duplicate page titles are left on the site.
- **News links:** three story links that pointed to the old rankings article now go to `/schools/` (`_tools/news.py`).
- Not done, waiting on Aanchal: Work with me numbers, photo and media kit; brand logos and corrected brand links on Brands I love.
  Later: per-school share pictures (about 1,200 images; worth planning first).

---

## 2026-12-20: simpler schools finder /schools/ (address first, plain words)

Anuj approved the design in "Schools page simplification" (website-designer channel): words only on the cards,
independent schools in their own row.

- **Address first:** `tool_html()` in `_tools/schools_page.py` now opens with one "Your home address" box and a
  "Find my schools" button, plus "Use my location" and "Search a school by name". The name search, city and sort
  menus, filters, map and full list fold behind "See all schools and filters" (ids `srQ`, `srMap`, `srList` kept).
  New heading "Find a good elementary school near home"; "B.C. elementary school rankings 2026-27" stays in the
  page title and the small line above. The top 10 lists, cities, guides and FAQ further down are unchanged.
- **Answer panel** (`assets/schools.js`, `answer()` and `findSchools()`): your catchment school in Vancouver and
  Surrey (boundary files as before), otherwise "Closest public school" with a link to the district's own lookup;
  up to 5 good public schools (about average or better, within 3 km, or 5 km if fewer than 3), best first;
  up to 3 independent schools in their own row marked tuition; a "Can my child get in?" box with that district's
  kindergarten dates (from `REG` in `schools_page.py`, passed in as `window.SR_REG`); "See all schools on a map".
  On computers a small map beside the answer shows home, the catchment outline and the picks.
- **Plain rating words:** `BANDS` in `_tools/school_rules.py` is the one place for the cut-offs (40 and 15 points
  from the B.C. average, 3-year school score; fewer than 20 students = too few to compare; trend 15 points; caution
  under 60% wrote). It reaches the page as `window.SR_WORDS`, read by the new `assets/school-words.js`.
- **Cards:** no number out of 10 or rank on the list. Each card shows a word chip; opened, it shows the 3-year words,
  trend, the latest year's reading and math words, a caution line when few wrote, facts, "Open school page" and
  Compare. Scores, ranks and the yearly chart sit behind "See test details". Map dots and legend use the words.
- **How ratings work** (`ratings_page()` in `_tools/school_guides.py`): new section "The words on the school finder"
  with the cut-offs and how many schools fall in each, made from the same `BANDS`.
- `pre_cards()` matches the new card. `check_site.py` now also requires the address box and `school-words.js` on
  /schools/. `SITE-RULES.md` has a short "School rating words" section.
- Not changed: school pages (number out of 10 and rank stay there), city pages, the compare page.
- Don't touch: `BANDS` wording or cut-offs without Anuj; keep the address box first.

---

## 2026-12-20: site rules, automatic site check, safer publishing

Anuj approved a new setup: Mikey (Content Bot) keeps writing, the Website Publisher keeps publishing, Ray's
daily workflow is retired, and design changes come through the website-designer channel.

- **`SITE-RULES.md`** (new, repo root): who does what, the files a writer may change, the files nobody changes
  without Anuj asking, the buckets (7 blog topics, 6 news topics, 5 recipe categories, recalls, key dates,
  This week, weekend guides), the required fields, and the steps before every push.
- **`_tools/check_site.py`** (new): checks the rules: required fields, valid buckets, key pages and features
  still there, every post/recipe/news story built and in `sitemap.xml`, one H1, title, description, working
  internal links and valid structured data on every page. Prints PASS or a list of problems (exit 1).
- **`.github/workflows/site-check.yml`** (new): runs `check_site.py` on every push to `main`. On failure it
  opens (or comments on) an issue titled "Site check failed", which emails the repo owner.
  GitHub Pages still publishes every push, so this warns after the fact; it can't block a push.
- **`_tools/apply_held.py`** (new) and **`_tools/published_patches.txt`** (new): the Publisher's safe way to
  publish Mikey's held-work patches. Applies only content files, drops the generated files (sitemaps,
  `llms.txt`, HTML) that the build remakes, refuses patches that touch design or code, builds, runs the
  site check and records the patch so it is never applied twice. `--pending` lists the ones not published yet,
  so a missed day is caught up the next morning. Every patch dated on or before Dec 19 counts as published.
- **`_tools/recipe_extra.py`**: `tags()` also reads `"pressure": True` and `"freezer": True` on a recipe, so new
  recipes join the Instant Pot and freezer-friendly collections without code changes.
- Why the Publisher stopped: it runs at about 5:30 AM Vancouver (13:31 UTC) and only looks for that day's patch. Since
  Dec 13 Mikey's patches have landed later in the day (Dec 18's at about 10 AM, Dec 19's at about noon), so
  the Publisher found nothing and never went back. Those days were published by hand on Dec 17 and Dec 19.
  The fix on the schedule side is Anuj's (run the Publisher later or twice, or Mikey earlier); the new
  `--pending` step means a late patch goes out on the next run instead of being skipped.
- Don't touch: `check_site.py`, `apply_held.py`, `site-check.yml` and `SITE-RULES.md` change only when Anuj asks.

---

## 2026-12-20: schools hub page /schools/ levelled up

- **`index_page()` in `_tools/schools_page.py`** rebuilt (new helpers `HUB_FAQ`, `POPULAR`, `_hub_row`, `hub_lists`). Search tool, map
  and URL unchanged.
- **Top of the page:** a one-line lead on what parents can do here and a trust line (schools, cities, FSA years, ratings date, How
  ratings work), then the search box straight away. "Or open a city" chips sit under the filters (`tool_html()` now takes an optional
  `under_search` bit; city pages pass nothing). Three task cards (compare schools, kindergarten 2027 dates, how ratings work) come
  after the list.
- **Under the tool (plain HTML, so search engines see it):** Top 10 public and Top 10 independent elementary schools in B.C. (small
  samples, online schools and secondary campuses left out), and the 5 most improved schools, taken from `school_stats.improved()` so
  they match the "Most improved" news story.
- **Rankings by city** now shows each city's top public school.
- **"Questions parents ask"**: 6 short answers with FAQPage JSON-LD, drawn only from this site's method and guides.
- **All cities A to Z** is folded into a tap-to-open section (links still in the page).
- **Search tool (hub and city pages):** one small line under the count explains that schools with fewer than 20 students tested keep
  their rank but are listed after the others (that's why the list can start at #2). The map is 260 px tall on phones.
- New JSON-LD on /schools/: two ItemLists (top public, top independent) and FAQPage.

---

## 2026-12-20: recipes section (filters, collections, meal plan page, toddler box, cooking tools)

- **New file `_tools/recipe_extra.py`** builds this. `build.py` imports it as `_RX`.
- **Filters on /recipes/:** 30 minutes or less, Vegetarian, Pressure cooker or Instant Pot, Freezer-friendly. They combine with the
  search box. Each recipe card now has a `data-g` attribute with its tags; the grid still shows in full with JavaScript off.
  Vegetarian and 30 minutes are worked out from each recipe. Pressure cooker and freezer-friendly are fixed lists (`PRESSURE`,
  `FREEZER`) taken from what each recipe's own method, tips and FAQs say. **When you add a recipe that uses a pressure cooker or says
  it freezes well, add its slug to that list.**
- **No nut-free or gluten-free filter on purpose:** a wrong allergen tag could hurt a child. Aanchal checks those first.
- **Collection pages:** `/recipes/30-minute/`, `/recipes/vegetarian/`, `/recipes/instant-pot/`, `/recipes/freezer-friendly/` (ItemList +
  BreadcrumbList JSON-LD, in the sitemap). Neutral one-line intros until Aanchal writes hers (`COLLECTION_INTRO_AANCHAL`).
- **Meal plan page `/recipes/meal-plan/`:** the week from the free PDF, each dinner linked, the PDF's tips and a download button.
  `PLAN` in `recipe_extra.py` copies the list in `_tools/make_guide.py`; if you change the PDF's week, change both.
- **"This season" row** on /recipes/ (now: "Cook once, eat twice this winter", the freezer-friendly recipes). Switch it with one value,
  `SEASON` in `recipe_extra.py` (`"freezer"`, `"lunchbox"`, `"diwali"` or `None`).
- **Every recipe page:** a "Keep screen on" button in the card (only where the browser supports it) and "Email me this recipe"
  (opens the reader's email app with the link). The shared "A note from me" text is gone; a note shows only once Aanchal writes one
  for that recipe in `NOTE`.
- **Toddler plate box:** ready but hidden. It shows on a recipe only after its row in `TODDLER` is filled in (age, the step to take the
  toddler portion out, which then gets highlighted, texture, allergens), with the Health Canada line under it.
- **Cross-links:** the kindergarten registration guide links to lunchbox recipes; the lunchbox page links back to it. Category pages
  list the collections.
- **Tracking:** filters push `recipe_filter` and the email button pushes `recipe_save` to the GTM dataLayer.
- All recipe and category URLs are unchanged. The live sitemap now lists every recipe, category and collection page.

**Waiting on Aanchal:** the toddler plate details and allergen check for each recipe (table sent to Anuj), her own notes, collection
intros, her photos (shot list sent to Anuj), and the guide pages (starting Indian food with a toddler, lunchbox, freezer prep,
spices), which aren't built because they would be empty without her advice.
**Waiting on Anuj:** an email tool for the signup form, and a yes before any ratings or reviews service.

---

## 2026-12-20: blog section (topics, new hub, Keep reading, search, post extras)

- **New file `_tools/blog_extra.py`** builds this. `build.py` imports it as `_BX`: the old `/blog/` hub code is replaced by
  `_BX.build(globals())`, and the blog post loop calls a few `_BX` helpers. Nothing else in the post loop changed.
- **7 topics** with pages at `/blog/topic/<slug>/`: working-mom-life, marriage, desi-family-life, postpartum, women-and-choice,
  fitness, vancouver-family-life. Each post's topic is in `POST_TOPIC` in `blog_extra.py`. **When you add a new post, add its slug
  there** (see `_tools/blog_checklist.md`).
- **Hub /blog/:** H1 "Blog", one line on who it's for, Aanchal's photo with a link to /about/, "Start here" (5 posts in `START_HERE`),
  topic chips, a search box, "Latest" 12 a page with real `/blog/page/2/` and `/page/3/`. Same email signup box as before.
- **Search** is a small static index, `data/blog-search.json`, rebuilt by every build. No new dependency.
- **Every post:** breadcrumb Blog › Topic (visible and in JSON-LD), a topic chip under the byline, "The fair pushback" sections boxed
  so the other side stands out, a "Reply to Aanchal" form (opens the reader's email app with their reply and a yes/no on quoting;
  nothing is stored on the site), and a "Keep reading" block (3 newer posts on the same topic plus one link to a news story, the
  weekend page or recipes).
- **Optional post fields** (all off until set): `seo_title`, `short_answer`, `transcripts`, `site_link`, `featured`. FAQ blocks now also
  get FAQPage JSON-LD (only the Hana Baby post has one today).
- **Tracking:** the reply form and the search push `blog_reply` and `blog_search` to the GTM dataLayer. GTM triggers for them are
  Anuj's to add.
- **CSS:** blog styles appended at the end of `assets/site.css`, plus a fix that removes the 80 px gaps inside the news and blog hub
  pages (nested sections).
- New files: `_tools/blog_checklist.md` (new post checklist, UTM tags), `_tools/blog_calendar.md` (empty two-a-week plan).
- All 30 post URLs are unchanged.

**Waiting on Aanchal:** her own 2-3 sentence intro for each topic page (`TOPIC_INTRO_AANCHAL`; neutral one-liners show until then),
the free downloads for postpartum and working mom life (`TOPIC_OFFER`, hidden until a file URL is set), `short_answer` text for
evergreen posts, and approval of any `seo_title` before it is set.

---

## 2026-12-20: news section (new hub, topic pages, recall tracker, weekend page, key dates)

- **New file `_tools/news_extra.py`** builds all of this. `build.py` now imports it as `_NX`: the old `/news/` hub code is
  replaced by `_NX.build(globals())`, which runs after the story pages.
- **Hub /news/:** H1 "News for B.C. parents", topic chips, "This week", "Recalls to check" (5 newest rows from the tracker),
  "Coming up" (next 3 key dates), a "This weekend with kids" card, "Latest" as compact cards (96 px thumbnail), 20 a page
  with real `/news/page/2/` links, a Picks row, then the Sunday brief signup (still an email link).
- **Topic pages:** `/news/recalls/`, `/news/money-and-benefits/`, `/news/schools-and-child-care/`, `/news/things-to-do/`,
  `/news/health-and-safety/`, `/news/work-and-leave/` (20 a page, CollectionPage + BreadcrumbList JSON-LD). Topics still come
  from `news_topic()` in `build.py`; nothing changed there.
- **Recall tracker** on `/news/recalls/`, from `_tools/recalls.json` (26 rows seeded from every recall story so far, including the
  second and third recalls in bundled stories). Search box and category buttons on top; the plain table works without JavaScript.
- **Every h2 in news and blog posts now has an id** (`render_blocks`), so the tracker can link to the exact recall in a bundled story.
- **Weekend page `/news/this-weekend-vancouver-kids/`:** always shows the newest `guide_weekend_*.py`. Keep making the weekly guide
  module and its `news.py` entry exactly as before. Once a weekend is over, its dated story URL becomes a redirect to this page and
  leaves the sitemap and hub (the Dec 11-13 one already has). GitHub Pages can't send real 301s, so these are the same
  meta-refresh + canonical redirects the site already uses.
- **Key dates `/news/key-dates/`** from `_tools/key_dates.json`: CCB and grocery benefit days, kindergarten registration windows,
  rink, pass and RESP grant dates, each with source and checked date. Past dates drop off at build time.
- **CCB page `/news/canada-child-benefit-payment-dates/`** (year-free, next payment first). The Dec 11 story now links to it and shows
  "This ended on Dec 11, 2026"; the 2027 story links to it too. These lines are added at build time in `_NX.prepare()`, so `news.py`
  is unchanged.
- **Articles:** breadcrumb Home > News > Topic (visible and JSON-LD), "More on {topic}" with 3 stories before the signup,
  "How we report" link in the small print, optional `ends` / `ended_link` and `author_note` story fields.
- **`/news/how-we-report/`** uses only what the site already says (sources, updates, contact, AdSense, Amazon.ca, /disclosure/).
- **Footer:** one line of news topic links plus Key dates (every page changed because of this and the CSS).
- **Editable without code:** `_tools/news_this_week.json` (Sundays), `_tools/recalls.json` (each recall story), `_tools/key_dates.json`
  (monthly). The weekly routine is in `_tools/news_checklist.md`.
- **Also:** the Surrey/Vancouver catchment result no longer calls a school with no FSA results a "new school" (`assets/schools.js`).
- **Not built (on purpose):** the email form and recall alert emails (no email tool yet); the seasonal pages (spring break, summer
  camps, a year-free Christmas markets page) because they would be empty. Keep the 2026 Christmas markets page live.
- **Waiting on Aanchal:** two-line topic intros if she wants her own (`TOPIC_INTRO_AANCHAL` in `news_extra.py`; neutral one-liners
  show until then), an author note per story (`author_note`), and confirming the "How we report" wording.
- **Ray, please:** add a row to `_tools/recalls.json` whenever you publish a recall story, and don't make new dated weekend URLs
  without the weekly guide module (the weekend page depends on it).

## 2026-12-20: schools section (clearer school pages, guides, ratings page, map fix)

- **School pages (all 1,238):**
  - H1 is now "{School} ranking 2026-27" (the title tag still says "FSA results" for search).
  - Score card opens with plain words ("Rated X out of 10 on B.C.'s Grade 4 and 7 reading and math tests"), explains FSA in
    one line, names the district ("Vancouver school district", not "SD39") and links to the new ratings page.
  - New "climbing / steady / slipping" label from the straight-line trend of the yearly ratings (needs 3+ years; +/-0.3 a year).
  - Small-sample note on the card when fewer than 20 students were expected to write or actually wrote.
  - Website (about 1,000 schools) and phone (where a contact fact has one) on the card. Websites come from
    `school_facts.json` sources: the one host only that school's facts use, or the school's folder on a district site
    (for example vsb.bc.ca/queen-elizabeth). See `website()` and `phone()`.
  - "Ask the school" instead of "None listed" / "Not listed" for grades, programs and care (also in `assets/compare.js`
    and the Vancouver neighbourhood pages).
  - Programs now also read activities, athletics and the intro; "string program" and "sports academy" are recognized.
  - New page order: card, About the school (intro merged with the address line), Aanchal's note, What parents should know,
    news, test results + yearly chart (fairer sentence listing every year) + how many wrote, nearby schools,
    "Schools like this one" (same type, similar size, shared programs, within 40 km), kindergarten dates and reminders
    (**public schools only** now), share a tip, questions parents ask.
  - Tidied display names cut short in the government list (`NAME_FIX`, `tidy_name()`): display only, slugs and URLs unchanged.
  - `BASE_MOD` moved to 2026-12-20 because every school page changed.
- **New pages:** `/schools/guides/` plus 5 guides (kindergarten registration by district, French immersion, catchments and
  cross-boundary, how to tour a school, public vs independent costs) and `/schools/how-ratings-work/` (formula with a worked
  example computed from live data). Every school page's "How ratings work" link points there now (`METHOD`).
- **Hub /schools/:** guide links and a kindergarten reminder box (still an email link until an email tool is picked).
- **Map fix (`assets/schools.js`):** the map now starts on Metro Vancouver and re-adds the dots once the school list arrives.
  It used to stay grey when the map opened before the list had loaded.
- **Kindergarten 2027 news story:** one line pointing to the guide, which is now the lasting page.
- **Yearly refresh:** `_tools/schools_refresh.py` rebuilds the data when new FSA results come out, keeps every old slug
  (URLs never change) and sends dropped schools to their city page (`data/schools-retired.json`).
- **Files:** `_tools/schools_page.py`, `_tools/school_guides.py` (new), `_tools/schools_refresh.py` (new),
  `_tools/schools_neighbourhoods.py`, `_tools/news_specials.py`, `assets/schools.js`, `assets/compare.js`, `assets/site.css`,
  plus the rebuilt pages.
- **Waiting on Aanchal:** each guide has an empty `aanchal` field in `_tools/school_guides.py`. Her own experience goes there;
  nothing shows until she writes it.
- **Ray, please don't:** rebuild the school page layout from your Dec 19 preview plan; it's done. Keep kindergarten dates and
  reminders off independent school pages.
- **Not done yet:** the "compared with similar schools" rating and the Student Learning Survey (data check first), the
  10-address catchment check, and the signup form (no email tool yet).

## 2026-12-20: change log started

- **What changed:** added this file. No site pages changed.
- **Files:** `CLAUDE-CHANGES.md`
- **Coming next, in this order:** schools, news, blog, recipes. Each section gets its own entry here once it is live.
- **Ray, please hold off on:** the school page preview you offered on Dec 19 (plain words at the top, new page
  order, programs, website and phone, fairer trend sentence, progress label, "schools like this one").
  Claude is building that now as part of the schools section, so two versions don't clash.

## Dec 27, 2026: news page "Updated" date
- The date beside "News for B.C. parents" now shows the newest story or update on the site. It used the "This week" box date (news_this_week.json), which is refreshed by hand and was stuck at Dec 23. The "This week" box still shows its own date.

## Dec 29, 2026: new /news/ page (approved by Anuj)
- One lead story, "Dates to know", a short recall list, Latest, Things to do and the Sunday brief. Each story shows once; stories whose `ends` date has passed leave by themselves. Older stories start on /news/page/2/.
- "This week", "Coming up" and the photo rows are gone. The weather box is one line (`assets/weather.js`), with the city picker and any warning.
- New optional story fields: `fact`, `deck`, `thumb`. New date fields: `title`, `sub`. See `_tools/news_checklist.md`.
- Photos come from our own copies in `images/hub/` (`_tools/hub_thumbs.py`).
- **Files:** `_tools/news_hub.py`, `news_extra.py`, `news_weather.py`, `hub_thumbs.py`, `news.py`, `key_dates.json`, `check_site.py`, `assets/weather.js`.

## Jan 1, 2027: two stories taken down (asked for by Anuj)
- The BC Assessment home values story and the Salman Khan New Year story are off the site. Their old addresses send visitors to Money and benefits and to Entertainment (the two `redirect` lines in `_tools/build.py`). Don't republish them.
