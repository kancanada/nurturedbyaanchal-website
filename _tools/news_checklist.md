# News update checklist (Claude, Dec 20, 2026)

- **Every Sunday:** rewrite the 3 to 5 "This week" lines in `_tools/news_this_week.json` (each starts with a verb: Check, Book, Note, Apply) and set `updated`.
- **Every Thursday:** make the weekend guide as before (a new `guide_weekend_YYYYMMDD.py` from `guide_template.py`, plus its entry in `news.py`). The page /news/this-weekend-vancouver-kids/ shows the newest one by itself, and last weekend's dated URL sends readers there once that weekend is over.
- **The day a recall story is published:** add a row for each recall in it to `_tools/recalls.json` (date, product, brand, reason, category, link). If the story covers several recalls, link to the heading with #anchor.
- **Last week of each month:** check every date in `_tools/key_dates.json` against its source, update `checked`, and add next month's dates.
- **When a story's event or deadline is over:** add `"ends": "YYYY-MM-DD"` (and optionally `"ended_link"`) to the story in `news.py`, so it shows "This ended on..." with a link to what's on now.
