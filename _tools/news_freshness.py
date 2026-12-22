"""How long since the newest news story went out? Used by .github/workflows/news-alert.yml.
Added by Claude on Dec 22, 2026 at Anuj's request ("we need to be the first one to report news"). See CLAUDE-CHANGES.md.

  python3 _tools/news_freshness.py          # prints the newest story and its age; exit 1 if older than 24 hours
  python3 _tools/news_freshness.py 36       # same, with another limit in hours
"""
import datetime as dt, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import news  # noqa: E402

VAN = dt.timezone(dt.timedelta(hours=-7))   # B.C. is on UTC-7 all year (SITE-RULES.md)


def when(item):
    raw = item.get("published") or (item.get("date", "") + "T06:00:00-07:00")
    try:
        t = dt.datetime.fromisoformat(raw)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=VAN)


def main(argv):
    limit = float(argv[0]) if argv else 24.0
    now = dt.datetime.now(dt.timezone.utc)
    stories = [(when(n), n) for n in news.NEWS]
    stories = [(t, n) for t, n in stories if t and t <= now]
    if not stories:
        print("No news stories found.")
        return 1
    t, n = max(stories, key=lambda x: x[0])
    hours = (now - t).total_seconds() / 3600
    print(f"Newest story: \"{n['title']}\" (/news/{n['slug']}/), published {t.astimezone(VAN):%b %d, %I:%M %p} Vancouver time, {hours:.0f} hours ago.")
    if hours > limit:
        print(f"STALE: no new news story in the last {limit:.0f} hours.")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
