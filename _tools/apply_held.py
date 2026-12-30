"""Apply one of Mikey's held-work patches safely, for the Website Publisher.
Added by Claude on Dec 20, 2026. See SITE-RULES.md ("Publishing") and CLAUDE-CHANGES.md.

  python3 _tools/apply_held.py --pending "Content Bot - Held work 2026-12-20.patch" "..."   # which of these names are not published yet
  python3 _tools/apply_held.py <saved patch file> "<doc name>"                              # apply one, build, check, record it

What it does: keeps only the content files a writer may change (list below), drops generated files (sitemaps, llms.txt, HTML),
which build.py remakes, refuses the whole patch if it touches design or code files, applies it with a 3-way merge,
runs build.py and check_site.py, and records the doc name in _tools/published_patches.txt so it is never applied twice.
Exit codes: 0 applied (or already published or already live), 2 refused (touches protected files), 3 didn't apply, 4 build or site check failed.
It never commits or pushes: the Publisher does that only after exit code 0."""
import os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LEDGER = os.path.join(ROOT, "_tools", "published_patches.txt")
CONTENT = re.compile(r"^_tools/(content|news|recipe_extras|recipe_methods|photos|picks|newsletter)\.py$"
                     r"|^_tools/(key_dates|recalls|news_this_week|focal)\.json$"
                     r"|^_tools/guide_(?!template)[a-z0-9_]+\.py$")
GENERATED = re.compile(r"(^|/)(sitemap\.xml|news-sitemap\.xml|llms\.txt)$|\.html$|^images/pins/|^data/(blog-search|app|notify)\.json$|^sw\.js$|^app\.webmanifest$|^assets/app/app\.js$")


SEEDED_THROUGH = "2026-12-19"   # every held-work patch dated on or before this day was already live on Dec 20, 2026


def ledger():
    return {l.strip() for l in open(LEDGER, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(LEDGER) else set()


def published(name):
    m = re.search(r"(\d{4}-\d{2}-\d{2})", name)
    return name.strip() in ledger() or bool(m and m.group(1) <= SEEDED_THROUGH)


def main(argv):
    if argv and argv[0] == "--pending":
        for name in argv[1:]:
            if not published(name) and "DRAFT" not in name.upper():
                print(name)
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 1
    path, name = argv
    if published(name):
        print(f"Already published: {name}")
        return 0
    text = open(path, encoding="utf-8").read()
    i = text.find("diff --git ")
    if i < 0:
        print("No diff found in the file.")
        return 3
    parts = re.split(r"(?m)^(?=diff --git )", text[i:])
    keep, dropped, refused = [], [], []
    for part in parts:
        m = re.match(r"diff --git a/(\S+) b/(\S+)", part)
        if not m:
            continue
        f = m.group(2)
        if GENERATED.search(f):
            dropped.append(f)
        elif CONTENT.match(f):
            keep.append(part)
        else:
            refused.append(f)
    if refused:
        print("REFUSED: this patch changes files a writer may not change (design or code). Nothing applied. Ask Anuj.")
        for f in refused:
            print("  -", f)
        return 2
    if not keep:
        print("Nothing to apply after dropping generated files.")
        return 3
    with tempfile.NamedTemporaryFile("w", suffix=".patch", delete=False, encoding="utf-8") as t:
        t.write("".join(keep) if "".join(keep).endswith("\n") else "".join(keep) + "\n")
    # Already live? (published another way, e.g. from Mikey's held/ branch by the publish-held workflow, or under another doc name)
    rv = subprocess.run(["git", "apply", "--reverse", "--check", "--whitespace=nowarn", t.name], cwd=ROOT, capture_output=True, text=True)
    if rv.returncode == 0:
        with open(LEDGER, "a", encoding="utf-8") as f:
            f.write(name.strip() + "\n")
        print(f"Already live: {name} (its changes are already on main). Recorded it; nothing else to publish.")
        return 0
    r = subprocess.run(["git", "apply", "--3way", "--whitespace=nowarn", t.name], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        print("Patch did not apply cleanly. Nothing should be pushed.\n" + r.stderr[-2000:])
        return 3
    files = [re.match(r"diff --git a/\S+ b/(\S+)", k).group(1) for k in keep]
    same = subprocess.run(["git", "diff", "--quiet", "HEAD", "--"] + files, cwd=ROOT).returncode == 0
    if same and not subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--"] + files, cwd=ROOT,
                                   capture_output=True, text=True).stdout.strip():
        with open(LEDGER, "a", encoding="utf-8") as f:
            f.write(name.strip() + "\n")
        print(f"Already live: {name} (applying it changed nothing). Recorded it; nothing else to publish.")
        return 0
    print(f"Applied {len(keep)} file(s); dropped generated: {', '.join(dropped) or 'none'}")
    for cmd in (["python3", "_tools/build.py"], ["python3", "_tools/check_site.py"]):
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        print(r.stdout[-3000:])
        if r.returncode:
            print(f"FAILED: {' '.join(cmd)}. Don't push. Undo with: git checkout -- . && git clean -fd _tools\n" + r.stderr[-2000:])
            return 4
    with open(LEDGER, "a", encoding="utf-8") as f:
        f.write(name.strip() + "\n")
    print(f"OK: {name} applied, built and checked. Commit and push.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
