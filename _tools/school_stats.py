"""Data tables for the school data articles (district ranking, most improved schools).
Built at build time from data/bc-schools-fsa.json, so the articles refresh with the yearly data."""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "bc-schools-fsa.json")))
META, SCHOOLS = D["meta"], [s for s in D["schools"] if not s.get("ol")]
try:
    import school_rules as RULES
    enrol = json.load(open(os.path.join(ROOT, "data", "school-enrolment.json")))["schools"]
    RULES.apply(D["schools"], enrol)
    SMALL = RULES.SMALL
except Exception:
    SMALL = 15
SITE = "https://nurturedbyaanchal.com"


def _pct(y, v):
    vals = sorted((x["tr"][y] for x in D["schools"] if y in x["tr"]), reverse=True)
    n = len(vals)
    r = 1 + sum(1 for t in vals if t > v)
    return round(10 * (n - r) / (n - 1), 1)


def link(s):
    return f'<a href="/schools/{s["slug"]}/">{html.escape(s["n"])}</a>'


def yl(y):
    return f"{y}-{str(int(y) + 1)[2:]}"


def districts(min_schools=8):
    """Public school districts ranked by the students-weighted average of their schools' FSA results (points vs B.C. average)."""
    by = {}
    for s in SCHOOLS:
        if s["t"] != "P" or not s.get("dn") or s["ex"] < SMALL:
            continue
        by.setdefault(s["dn"], []).append(s)
    rows = []
    for dn, xs in by.items():
        if len(xs) < min_schools:
            continue
        w = sum(x["ex"] for x in xs)
        avg = sum(x["s"] * x["ex"] for x in xs) / w
        hi = sum(1 for x in xs if x["rt"] >= 7) / len(xs)
        best = max(xs, key=lambda x: x["rt"])
        rows.append(dict(dn=int(dn), name=xs[0]["d"], n=len(xs), avg=avg, hi=hi, best=best))
    rows.sort(key=lambda r: -r["avg"])
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    return rows


def improved(n=20, first=None, last=None):
    ys = META["years"]
    first, last = first or ys[0], last or ys[-1]
    out = []
    for s in SCHOOLS:
        if s["ex"] >= SMALL and all(y in s["tr"] for y in ys):
            a = round((_pct(ys[0], s["tr"][ys[0]]) + _pct(ys[1], s["tr"][ys[1]])) / 2, 1)
            b = round((_pct(ys[-2], s["tr"][ys[-2]]) + _pct(ys[-1], s["tr"][ys[-1]])) / 2, 1)
            out.append(dict(s=s, a=a, b=b, d=round(b - a, 1)))
    out.sort(key=lambda r: -r["d"])
    return out[:n], first, last, len(out)


def district_table():
    rows = districts()
    body = [[str(r["rank"]), f'{html.escape(r["name"])} (SD{r["dn"]})', f'{r["avg"]:+.0f}', f'{r["hi"] * 100:.0f}%', str(r["n"]),
             f'{link(r["best"])} ({r["best"]["rt"]}/10)'] for r in rows]
    return ['Rank', 'School district', 'Points vs B.C. average', 'Schools rated 7+', 'Public schools ranked', 'Top public school'], body


def improved_table(n=20):
    rows, f, l, tot = improved(n)
    body = [[str(i), link(r["s"]), html.escape(r["s"]["c"]), "Public" if r["s"]["t"] == "P" else "Independent", f'{r["a"]:.1f}', f'{r["b"]:.1f}', f'+{r["d"]:.1f}']
            for i, r in enumerate(rows, 1)]
    return ['#', 'School', 'City', 'Type', f'Rating {yl(META["years"][0])} and {yl(META["years"][1])}', f'Rating {yl(META["years"][-2])} and {yl(META["years"][-1])}', 'Change'], body, f, l, tot


if __name__ == "__main__":
    h, b = district_table()
    for r in b[:15]: print(r[:5], r[5][-40:])
    print('...', len(b))
    for r in b[-5:]: print(r[:5])
    h, b, f, l, tot = improved_table()
    print(f, l, tot)
    for r in b: print(r)
