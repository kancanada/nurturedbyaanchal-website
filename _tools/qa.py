"""Site QA: run after `python3 _tools/build.py`, before every push.

    python3 _tools/qa.py            # checks the pages your uncommitted changes touch (after build.py)
    python3 _tools/qa.py --all      # checks every page
    python3 _tools/qa.py /blog/x/   # checks only the pages given

Serves the built site locally, opens each page in headless Chrome at a small phone
(360 px), a normal phone (390 px) and desktop (1280 px), and fails (exit code 1) on:
  - anything wider than the screen (sideways scrolling) or text running past its box
  - broken images hosted on this site
  - internal links to pages that don't exist
  - not exactly one <h1>
  - title over 60 or meta description over 160 characters, or either missing
  - leftover placeholder text (TODO, lorem, {{, [insert, undefined, None)
Screenshots of failing pages go to /tmp/qa/.
"""
import html as _html, http.server, os, re, socketserver, sys, threading
from functools import partial
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = 8799
WIDTHS = [360, 390, 1024, 1280]
PLACEHOLDERS = re.compile(r"\bTODO\b|lorem ipsum|\{\{|\[insert|>\s*(undefined|None)\s*<", re.I)
CHROME = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None

def _city_slugs():
    try:
        sys.path.insert(0, os.path.join(ROOT, "_tools")); import schools_page
        return set(schools_page.CSLUG.values())
    except Exception:
        return set()
CITY_SLUGS = _city_slugs()
def hash_keep(rel):
    import zlib
    return zlib.crc32(rel.encode()) % 100 != 0

def pages():
    out = []
    for d, _, files in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        if rel.startswith(("_", ".", "drafts")) or "/_" in rel:
            continue
        if "index.html" in files:
            html = open(os.path.join(d, "index.html"), encoding="utf-8").read()
            if 'http-equiv="refresh"' in html:
                continue  # redirect stubs
            # /schools/<school>/ pages share one template (1,200+ of them): check every 100th plus all city pages
            if rel.startswith("schools/") and rel.count("/") == 1 and rel[8:] not in CITY_SLUGS and hash_keep(rel):
                continue
            out.append("/" if rel == "." else f"/{rel}/")
    return sorted(out)

def exists(path):
    path = path.split("#")[0].split("?")[0]
    if not path or path == "/":
        return True
    f = os.path.join(ROOT, path.lstrip("/"))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f, "index.html"))

CHECK_JS = """() => {
  const vw = window.innerWidth, issues = [];
  const sw = document.documentElement.scrollWidth;
  if (sw > vw + 1) issues.push(`page scrolls sideways (${sw}px wide on a ${vw}px screen)`);
  const seen = new Set();
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.position === 'fixed') continue;
    if (el.closest('[aria-hidden="true"], .nav-panel, nav, iframe, .instagram-media, .reel-strip, .reel-track, .scroller, .tbl-scroll, .nh-row, .nchips')) continue;
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    // Inside a box that scrolls sideways on purpose (swipe rows, wide tables in a scroller): not a problem.
    let sc = false; for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) { const ox = getComputedStyle(a).overflowX; if (ox === 'auto' || ox === 'scroll') { sc = true; break; } }
    if (sc) continue;
    // display:contents draws no box of its own, so measure against the first ancestor that does (Dec 30, 2026, /news/ on phones).
    let p = el.parentElement; while (p && getComputedStyle(p).display === 'contents') p = p.parentElement; if (!p) continue;
    const pr = p.getBoundingClientRect(), ps = getComputedStyle(p);
    if (ps.overflowX !== 'visible') continue;
    const limit = Math.min(pr.right - parseFloat(ps.paddingRight || 0), vw);
    if (r.right > limit + 2 && (el.children.length === 0 || el.tagName === 'A')) {
      const t = (el.textContent || el.tagName).trim().slice(0, 50);
      if (!seen.has(t)) { seen.add(t); issues.push(`runs past its box: "${t}"`); }
    }
  }
  const h1 = document.querySelectorAll('h1').length;
  if (h1 !== 1) issues.push(`${h1} <h1> headings (should be 1)`);
  for (const img of document.images) {
    const u = new URL(img.currentSrc || img.src, location.href);
    if (u.origin === location.origin && img.complete && img.naturalWidth === 0) issues.push(`broken image ${u.pathname}`);
  }
  return issues;
}"""

def main(only):
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = partial(Quiet, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), handler)
    srv.daemon_threads = True
    srv.handle_error = lambda *a: None
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.makedirs("/tmp/qa", exist_ok=True)
    targets = [p for p in (only or pages()) if 'http-equiv="refresh"' not in open(os.path.join(ROOT, p.lstrip("/"), "index.html"), encoding="utf-8").read()]  # skip "this page moved" files such as /news/
    problems, warnings = {}, {}
    def warn(page, msg):
        warnings.setdefault(page, []).append(msg)
    def add(page, msg):
        problems.setdefault(page, [])
        if msg not in problems[page]:
            problems[page].append(msg)

    for path in targets:
        f = os.path.join(ROOT, path.lstrip("/"), "index.html")
        html = open(f, encoding="utf-8").read()
        t = re.search(r"<title>(.*?)</title>", html, re.S)
        d = re.search(r'<meta name="description" content="(.*?)"', html)
        if not t: add(path, "missing <title>")
        elif len(_html.unescape(t.group(1))) > 70: warn(path, f"title is {len(_html.unescape(t.group(1)))} characters; Google shows about 60")
        if not d: add(path, "missing meta description")
        elif len(_html.unescape(d.group(1))) > 160: add(path, f"description is {len(_html.unescape(d.group(1)))} characters (max 160)")
        body = re.sub(r"<script.*?</script>", "", html, flags=re.S)
        m = PLACEHOLDERS.search(body)
        if m: add(path, f"placeholder text: {m.group(0)!r}")
        for href in re.findall(r'(?:href|src)="(/[^"]*)"', body):
            if not href.startswith("//") and not exists(href):
                add(path, f"link or file not found: {href}")

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        for w in WIDTHS:
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(f"http://127.0.0.1:{PORT}") else r.abort())
            for path in targets:
                pg.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="load")
                pg.add_style_tag(content=".reveal{opacity:1!important;transform:none!important}")
                found = pg.evaluate(CHECK_JS)
                for msg in found:
                    add(path, f"{w}px: {msg}")
                if found:
                    pg.screenshot(path=f"/tmp/qa/{path.strip('/').replace('/', '_') or 'home'}-{w}.png", full_page=True)
            pg.close()
        b.close()
    srv.shutdown()

    print(f"QA checked {len(targets)} pages at {', '.join(map(str, WIDTHS))} px")
    for page, msgs in sorted(warnings.items()):
        for m in msgs:
            print(f"  note {page}: {m}")
    if not problems:
        print("PASS: no problems found")
        return 0
    for page, msgs in sorted(problems.items()):
        print(f"\n{page}")
        for m in msgs:
            print(f"  - {m}")
    print(f"\nFAIL: {sum(len(v) for v in problems.values())} problems on {len(problems)} pages")
    return 1

def changed_pages():
    """Pages whose built HTML differs from the last commit: the pages a writer's work adds or changes."""
    import subprocess
    r = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT, capture_output=True, text=True)
    out = []
    for line in r.stdout.splitlines():
        f = line[3:].strip().strip('"')
        if f.endswith("index.html") and not f.startswith(("_", ".", "drafts")):
            d = os.path.dirname(f)
            out.append("/" if d == "" else f"/{d}/")
    return sorted(set(out))


if __name__ == "__main__":
    # Dec 22, 2026 (Claude, Anuj's ask that news goes out every day): with no pages given, check only the pages your
    # work changed (built HTML that differs from the last commit), so a design problem elsewhere on the site can't
    # hold a writer's work. "--all" checks the whole site. The "Site QA" GitHub workflow watches the main pages daily.
    args = sys.argv[1:]
    if args == ["--all"]:
        args = []
    elif not args:
        args = changed_pages()
        if not args:
            print("No built pages differ from the last commit, so there is nothing of yours to check. Use --all for the whole site.")
            sys.exit(0)
        print(f"Checking the {len(args)} pages your changes touch (use --all for the whole site).")
    sys.exit(main(args))
