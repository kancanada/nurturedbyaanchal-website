#!/usr/bin/env python3
"""Collect the latest news for each school page. Runs nightly in GitHub Actions; no AI.

Sources:
  1. The school's own website feed (<site>/feed/), for schools whose website we know
     (from _tools/school_facts.json links).
  2. Google News search for the school's exact name plus its city.

Each night it refreshes every school with a known website, plus about 1/7 of the
others (rotating by weekday), so all 1,238 are covered once a week.
Writes data/school_news.json: {slug: {"checked": "YYYY-MM-DD", "items": [...]}}.
"""
import json
import re
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "school_news.json"
UA = "Mozilla/5.0 (compatible; NurturedByAanchalBot/1.0; +https://nurturedbyaanchal.com/)"
MAX_ITEMS = 3
MAX_AGE = timedelta(days=365)


def get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def parse_rss(raw):
    items = []
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return items
    for it in root.iter("item"):
        title = unescape((it.findtext("title") or "").strip())
        link = (it.findtext("link") or "").strip()
        pub = it.findtext("pubDate") or ""
        src = it.find("source")
        try:
            dt = parsedate_to_datetime(pub)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
        except Exception:
            continue
        if title and link:
            items.append({"title": title, "link": link, "date": dt.date().isoformat(), "_dt": dt,
                          "source": unescape(src.text.strip()) if src is not None and src.text else ""})
    return items


def school_feed(site):
    try:
        items = parse_rss(get(site.rstrip("/") + "/feed/"))
    except Exception:
        return []
    host = re.sub(r"^https?://(www\.)?", "", site).split("/")[0]
    for i in items:
        i["source"] = "School website"
        i["host"] = host
    return items


STOP = re.compile(r"\b(elementary|school|community|traditional|ecole|école|annex|primary|middle|fine arts|the|of|st\.?|saint)\b", re.I)
BAD = re.compile(r"obituar|memorial|funeral|legacy\.com|in memoriam|voting|election|polling|polls", re.I)


def relevant(i, name):
    if BAD.search(i["title"]) or BAD.search(i.get("source", "")):
        return False
    if re.search(r"\bschools?\b|school district", i.get("source", ""), re.I):
        return True
    core = re.sub(r"\s+", " ", STOP.sub(" ", name)).strip().lower()
    return len(core) >= 4 and core in i["title"].lower()


def google_news(name, city):
    q = f'"{name}" {city}'
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode({"q": q, "hl": "en-CA", "gl": "CA", "ceid": "CA:en"})
    try:
        items = parse_rss(get(url))
    except Exception:
        return []
    out = []
    for i in items:
        # Google adds " - Publisher" to titles; keep the publisher separately
        if " - " in i["title"]:
            t, pub = i["title"].rsplit(" - ", 1)
            i["title"], i["source"] = t.strip(), i["source"] or pub.strip()
        if relevant(i, name):
            out.append(i)
    return out


def main():
    schools = json.loads((ROOT / "data" / "bc-schools-fsa.json").read_text(encoding="utf-8"))["schools"]
    facts = json.loads((ROOT / "_tools" / "school_facts.json").read_text(encoding="utf-8")) if (ROOT / "_tools" / "school_facts.json").exists() else {}
    store = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    today = date.today()
    now = datetime.now(timezone.utc)
    done = 0
    for s in schools:
        slug = s["slug"]
        site = (facts.get(slug, {}).get("links") or {}).get("school_website")
        due = bool(site) or zlib.crc32(slug.encode()) % 7 == today.weekday()
        if not due:
            continue
        items = (school_feed(site) if site else []) + google_news(s["n"], s["c"])
        seen, fresh = set(), []
        for i in sorted(items, key=lambda x: x["_dt"], reverse=True):
            key = i["title"].lower()
            if key in seen or now - i["_dt"] > MAX_AGE:
                continue
            seen.add(key)
            i.pop("_dt", None)
            fresh.append(i)
        store[slug] = {"checked": today.isoformat(), "items": fresh[:MAX_ITEMS]}
        done += 1
        time.sleep(1.2)
    OUT.write_text(json.dumps(store, indent=0, ensure_ascii=False) + "\n", encoding="utf-8")
    with_news = sum(1 for v in store.values() if v["items"])
    print(f"Checked {done} schools. {with_news} of {len(store)} have news.")


if __name__ == "__main__":
    main()
