"""Yearly refresh of the school rankings, for when the ministry publishes a new year of FSA results (usually early in the year).
Added by Claude on Dec 20, 2026 (schools Brief 4). Keeps every school page address the same.

Steps:
  1. Download the two open data files into _tools/data_raw/ (not committed), named fsa.csv and locations.csv:
       FSA results, school level:  https://catalogue.data.gov.bc.ca/dataset/bc-schools-foundation-skills-assessment-fsa-
       K-12 school list (locations): https://catalogue.data.gov.bc.ca/dataset/bc-schools-k-12-with-francophone-indicators
     (schools_data.py lists the exact files used last time.)
  2. Run:  python3 _tools/schools_refresh.py
     Optional: python3 _tools/schools_enrol.py   (school size and grades, downloads its own file)
  3. Check the summary it prints, run python3 _tools/qa.py, then publish.

What it does:
  - Rebuilds data/bc-schools-fsa.json with schools_data.py.
  - Gives every school that was already listed its old slug back, even if the province renamed it, so URLs never change.
  - Schools that drop out of the data get a redirect to their city page (data/schools-retired.json), instead of a dead link.
  - Moves the "updated" dates in schools_page.py (BASE_MOD, DATE_LABEL) to today and rebuilds the site.
Titles ("ranking 2027-28") and the years in the text follow the data automatically."""
import json, os, re, subprocess, sys, tempfile
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "bc-schools-fsa.json")
RETIRED = os.path.join(ROOT, "data", "schools-retired.json")
RAW = os.path.join(ROOT, "_tools", "data_raw")
PAGE = os.path.join(ROOT, "_tools", "schools_page.py")


def main():
    for f in ("fsa.csv", "locations.csv"):
        if not os.path.exists(os.path.join(RAW, f)):
            sys.exit(f"Missing {os.path.join(RAW, f)}. See step 1 at the top of this file.")
    old = json.load(open(DATA, encoding="utf-8"))
    old_slug = {s["id"]: s["slug"] for s in old["schools"]}
    old_city = {s["id"]: s["c"] for s in old["schools"]}
    tmp = os.path.join(tempfile.mkdtemp(), "new.json")
    subprocess.run([sys.executable, os.path.join(ROOT, "_tools", "schools_data.py"), RAW, tmp], check=True)
    new = json.load(open(tmp, encoding="utf-8"))
    taken = set()
    for s in new["schools"]:                      # old slugs first, so nobody else can take them
        if s["id"] in old_slug:
            s["slug"] = old_slug[s["id"]]
            taken.add(s["slug"])
    for s in new["schools"]:
        if s["id"] not in old_slug and s["slug"] in taken:
            s["slug"] = f'{s["slug"]}-{s["id"]}'
        taken.add(s["slug"])
    json.dump(new, open(DATA, "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    new_ids = {s["id"] for s in new["schools"]}
    retired = json.load(open(RETIRED, encoding="utf-8")) if os.path.exists(RETIRED) else {}
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower().replace("'", "")).strip("-")
    gone = [i for i in old_slug if i not in new_ids]
    for i in gone:
        retired[old_slug[i]] = f"/schools/{slug(old_city[i])}/"
    for s in new["schools"]:                     # a school that came back gets its page back
        retired.pop(s["slug"], None)
    json.dump(retired, open(RETIRED, "w", encoding="utf-8"), indent=1, sort_keys=True)
    today = date.today()
    t = open(PAGE, encoding="utf-8").read()
    t = re.sub(r'BASE_MOD = "[^"]*"', f'BASE_MOD = "{today.isoformat()}"', t)
    t = re.sub(r'DATE_LABEL = "[^"]*"', f'DATE_LABEL = "{today.strftime("%B")} {today.day}, {today.year}"', t)
    open(PAGE, "w", encoding="utf-8").write(t)
    subprocess.run([sys.executable, os.path.join(ROOT, "_tools", "build.py")], check=True, cwd=ROOT)
    print(f'Latest FSA year: {old["meta"]["last"]} -> {new["meta"]["last"]}. Schools: {len(old_slug)} -> {len(new_ids)}.')
    print(f"New schools: {len(new_ids - set(old_slug))}. Dropped (now redirect to their city page): {len(gone)}.")
    print("Next: python3 _tools/qa.py, check a few school pages, then publish.")


if __name__ == "__main__":
    main()
