# Alerts service

What it is: one small function and one private list, in Anuj's own free Supabase project (Canada Central). The site stays static.

How an alert goes out:
1. A writer adds `notify` to a story in `_tools/news.py` (see `_tools/notify_guide.md`).
2. The normal build puts it in `/data/notify.json`, and the normal publish puts that live.
3. Every 5 minutes the function reads that file. Ten minutes after the story's publish time it checks that the story opens, then sends the alert to the phones that chose the topic.

Nobody runs a send command, and no key is typed or pasted anywhere. The function makes its own signing key the first time it runs and keeps it in the private list.

Limits (at the top of `index.ts`): 1 ordinary alert a day and 4 in 7 days per phone; up to 2 urgent ones a day on top; 4 stories a day in all; ordinary 8 AM to 8 PM, urgent 7 AM to 9 PM, Vancouver time; nothing older than 14 hours.

What it keeps per phone: the browser's push address, its two lock keys, the topics, sign-up date, last-seen date, and the days in the last week it got an alert. No name, email, phone number, IP address or location. Deleted when the parent turns alerts off, when the phone reports the app is gone, or after a year unused. If this changes, change `privacy_html()` in `_tools/pwa.py` too.

## Setting it up (after Anuj makes the free account and connects it)
1. New project, region Canada (Central), Free plan.
2. Run `schema.sql`.
3. Deploy `index.ts` as the function `push` with "verify JWT" off (parents have no account to sign in with).
4. Open `/functions/v1/push/key` once: it should answer with a public key.
5. Run `cron.sql` with the project's reference filled in.
6. Put `https://PROJECT.supabase.co/functions/v1/push` in `ALERTS_API` in `_tools/pwa.py`, build, check, and test on a real iPhone and Android phone while `STAGE` is still "test".

Free plan: a project sleeps after about a week with little activity. The 5-minute timer should keep it awake; check after the first quiet week.

Tests: `test.ts` (its first lines say how to run it).
Pause all alerts: `select cron.unschedule('nba-alerts');`. Numbers: `select * from push.summary;`.
