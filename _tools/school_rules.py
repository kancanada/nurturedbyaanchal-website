"""Ranking rules for the schools section (Brief 1, item 4).
- Online and distributed-learning schools: flag ol=1, no city rank (listed on /schools/online/).
- Schools that also teach secondary grades (K-12 or secondary campuses): flag k12=1, labelled, kept out of top lists.
- Small samples (fewer than 20 students expected to write) stay listed but are kept out of top lists and city ranks (uses ex)."""
import json, os, re, sys
ONLINE = re.compile(r"online|distributed|virtual|\bDL\b|distance|home ?learn|e-?learn|island connected", re.I)
SECONDARY = re.compile(r"secondary|k-12|\bsenior\b", re.I)
SMALL = 20


def apply(out, enrol=None):
    """enrol: {school number: {"ft": facility type}} from data/school-enrolment.json (marks online learning schools)."""
    # one spelling per city ("Fort St. John" and "Fort St John" are the same place): keep the most common spelling
    key = lambda c: re.sub(r"[^a-z0-9]+", "", c.lower())
    spell = {}
    for o in out:
        spell.setdefault(key(o["c"]), []).append(o["c"])
    for o in out:
        v = spell[key(o["c"])]; o["c"] = max(set(v), key=lambda x: (v.count(x), x))
    for o in out:
        o["ol"] = int(bool(ONLINE.search(o["n"])) or "Online" in ((enrol or {}).get(o["id"]) or {}).get("ft", ""))
        o["k12"] = int(bool(SECONDARY.search(o["n"])) and not o["ol"])
    city = {}
    for o in out:
        if not top_ok(o):                  # online, secondary campuses and small samples get no city rank
            o["cr"] = o["cn"] = None
            continue
        city.setdefault(o["c"], []).append(o)
    for lst in city.values():
        for o in lst:
            o["cr"] = 1 + sum(1 for x in lst if x["s"] > o["s"]); o["cn"] = len(lst)
    return out


def top_ok(o):
    """Can this school appear in a top-10 / top-20 list?"""
    return not o.get("ol") and not o.get("k12") and o["ex"] >= SMALL


if __name__ == "__main__":
    p = sys.argv[1]
    d = json.load(open(p, encoding="utf-8"))
    ep = os.path.join(os.path.dirname(os.path.abspath(p)), "school-enrolment.json")
    apply(d["schools"], json.load(open(ep))["schools"] if os.path.exists(ep) else None)
    json.dump(d, open(p, "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    print(sum(o["ol"] for o in d["schools"]), "online,", sum(o["k12"] for o in d["schools"]), "k12")


# ---- Plain rating words (Claude, Dec 20, 2026; "Schools page simplification", approved by Anuj) ----
# One place for the cut-offs and wording. The hub page, the school cards (assets/schools.js reads WORDS_JS via
# window.SR_WORDS) and "How ratings work" all use these. The cut-offs are our own choice, not the ministry's.
# Gap = school's average FSA score minus the B.C. average (overall: the 3-year score "s"; subjects: latest year).
BANDS = [  # (lowest gap in band, key, words, short words, phrase in a sentence)
    (40, "wa", "Well above B.C. average", "well above average", "well above the B.C. average"),
    (15, "a", "Above B.C. average", "above average", "above the B.C. average"),
    (-14.999, "av", "About the B.C. average", "about average", "about the B.C. average"),
    (-39.999, "b", "Below B.C. average", "below average", "below the B.C. average"),
    (-1e9, "wb", "Well below B.C. average", "well below average", "well below the B.C. average"),
]
CHIP = {"wa": "Well above average", "a": "Above average", "av": "About average", "b": "Below average", "wb": "Well below average", "few": "Too few to compare"}
FEW = "Too few students to compare"
TREND_GAP = 15        # points between the first two and last two years for "Improving" / "Slipping lately"
LOW_TURNOUT = 60      # % of expected students who wrote; below this, add a caution line


def band(gap):
    for lo, k, *_ in BANDS:
        if gap >= lo:
            return k
    return "wb"


def words(k, i=2):
    """i: 2 = words, 3 = short words, 4 = phrase."""
    return next(b[i] for b in BANDS if b[1] == k)


def verdict(o):
    return "few" if o["ex"] < SMALL else band(o["s"])


WORDS_JS = {"bands": [[b[0], b[1], b[2], b[3], b[4]] for b in BANDS], "chip": CHIP, "few": FEW,
            "small": SMALL, "trend": TREND_GAP, "low": LOW_TURNOUT}
