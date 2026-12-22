"""IndexNow: tell Bing (and the other IndexNow search engines) about new and changed pages right after they go live.
Added by Claude on Dec 22, 2026 at Anuj's request (Bing feeds ChatGPT and Copilot search). See CLAUDE-CHANGES.md.

Run from the repo root:
  python3 _tools/indexnow.py --since <commit>          # pages changed between <commit> and HEAD
  python3 _tools/indexnow.py --url https://nurturedbyaanchal.com/news/  [--url ...]   # these pages only
  add --dry-run to print the list without sending.

The key file sits at the site root (<KEY>.txt) so the search engines can check that the ping is really from this site.
The workflow .github/workflows/indexnow.yml runs this after every GitHub Pages deploy.
"""
import argparse, json, os, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HOST = "nurturedbyaanchal.com"
KEY = "a3d41164369bc0008949968f8b3f1e9d"
ENDPOINT = "https://api.indexnow.org/indexnow"
BATCH = 10000  # IndexNow's limit per request
SKIP_DIRS = ("_tools/", "assets/", "data/", "images/", ".github/")
SKIP_FILES = {"404.html"}


def to_url(path):
    """Map a file in the repo to its page address, or None if it isn't a page."""
    if not path.endswith(".html") or path in SKIP_FILES or path.startswith(SKIP_DIRS):
        return None
    if path == "index.html":
        return f"https://{HOST}/"
    if path.endswith("/index.html"):
        return f"https://{HOST}/{path[:-len('index.html')]}"
    return f"https://{HOST}/{path}"


def changed_since(sha):
    out = subprocess.run(["git", "diff", "--name-only", "--no-renames", f"{sha}..HEAD"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    urls = [u for u in (to_url(p.strip()) for p in out.splitlines()) if u]
    # Top-level pages (home, hubs) first, then deeper ones.
    urls.sort(key=lambda u: (u.count("/"), u))
    return list(dict.fromkeys(urls))


def send(urls):
    for i in range(0, len(urls), BATCH):
        chunk = urls[i:i + BATCH]
        body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": chunk}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    code = r.status
            except urllib.error.HTTPError as e:
                code = e.code
            # 403 can happen while IndexNow is still checking the key file (seen on the first send, Dec 22), 429 when busy.
            if code in (403, 429) and attempt < 2:
                print(f"IndexNow: answer {code}, trying again in 60 seconds")
                time.sleep(60)
                continue
            break
        # 200 = received, 202 = received and key check pending. Anything else is a problem.
        print(f"IndexNow: sent {len(chunk)} URL(s), answer {code}")
        if code not in (200, 202):
            print({400: "bad request", 403: "key not valid (is the key file live?)", 422: "URLs don't match the host or key",
                   429: "too many requests"}.get(code, "unexpected answer"))
            return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since")
    ap.add_argument("--url", action="append", default=[])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    urls = list(a.url) + (changed_since(a.since) if a.since else [])
    if not urls:
        print("IndexNow: no changed pages, nothing to send.")
        return 0
    for u in urls[:20]:
        print("  ", u)
    if len(urls) > 20:
        print(f"   ... and {len(urls) - 20} more")
    if a.dry_run:
        return 0
    return 0 if send(urls) else 1


if __name__ == "__main__":
    sys.exit(main())
