# Changes made by Claude (website designer)

Anuj asked Claude, working from his "website-designer" channel, to build and publish the rest of the
schools, news, blog and recipes redesign directly in this repo. Ray (the "Website manager - Ray" chat)
and the daily Website Publisher keep working on the same code, so every change Claude makes is logged here.

**Ray: read the newest entries below before each day's work.**

- Build on these changes. Don't undo or rewrite them without asking Anuj first.
- Each entry lists the source files Claude changed (mostly under `_tools/`). If you also need to edit one of
  those files, pull the latest `main` first so you start from Claude's version.
- "Don't touch" notes in an entry mean exactly that: leave those parts alone and tell Anuj if they look wrong.
- Claude always pulls and rebases on the latest `main` before pushing, keeps every existing URL, rebuilds
  with `python3 _tools/build.py` and runs the checks before publishing.
- Anything that needs Aanchal's own words or photos is left as a clearly marked placeholder, listed in the
  entry under "Waiting on Aanchal". Please don't fill those in yourself.
- Signup forms: no email tool is picked yet. The current email links stay until Anuj chooses one.

Newest entries go at the top.

---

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
