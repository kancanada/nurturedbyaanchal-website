# Blog: new post checklist (added by Claude, Dec 20, 2026)

Before a post goes live:
1. Add it to POSTS in `_tools/content.py` (title, slug, date, date_label, summary, read, image, blocks).
2. Add its slug to `POST_TOPIC` in `_tools/blog_extra.py` with one of the 7 topics. A post with no topic still builds, but gets no breadcrumb topic, no chip and no Keep reading.
3. Title: under 60 characters if possible. If the H1 is long or clever, add a plain `seo_title` (only after Anuj and Aanchal OK it).
4. Summary: under 160 characters; it is the search description.
5. Image with alt text (add the file to ALBUM_ALT in build.py if it is new).
6. Paid or gifted? Add a `disclosure` line.
7. Evergreen post? Ask Aanchal for a 2 to 3 sentence `short_answer`, and add an `('faq', [(q, a), ...])` block if readers ask the same questions. FAQ blocks get FAQPage markup automatically.
8. A "The fair pushback" heading is boxed automatically. Keep the other side fair.
9. Video transcript? Add `transcripts: {"<YouTube id>": "text"}`.
10. Run `python3 _tools/build.py`, check the post on a phone, then publish. Add a line to CLAUDE-CHANGES.md if you changed code.

Pace: two posts a week (for example Tuesday and Friday). Plan them in `_tools/blog_calendar.md`.

Tracking (Google Tag Manager, container already on the site): the blog pushes `blog_reply` (Reply to Aanchal form opened in email) and `blog_search` (first search on a page) to the dataLayer. To count them, add matching Custom Event triggers in GTM. That is a GTM setting, so it is Anuj's to do.

Links shared from Instagram and YouTube: add UTM tags so they show up in analytics, for example
`?utm_source=instagram&utm_medium=social&utm_campaign=blog` (bio link), `utm_source=youtube&utm_medium=video&utm_campaign=blog` (descriptions), `utm_source=newsletter&utm_medium=email&utm_campaign=sunday` (emails).
