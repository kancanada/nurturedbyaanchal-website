"""Build /data/bc-schools-fsa.json for the school rankings tool.
Sources (Open Government Licence - British Columbia), downloaded into _tools/data_raw/ (not committed):
  FSA 2021/22 onward, school level: https://catalogue.data.gov.bc.ca/dataset/5554165d-e365-422f-bf85-4f6e4c9167dc/resource/d9377320-2c9e-4a3a-ba4a-af84ae3e344c/download/foundational_skills_assessment_2021-22_to_2024-25_residents_only.csv
  K-12 school locations: https://catalogue.data.gov.bc.ca/dataset/95da1091-7e8c-4aa6-9c1b-5ab159ea7b42/resource/5832eff2-3380-435e-911b-5ada41c1d30b/download/bc_k12_schools_2026_databc_07_update.csv
Method: for each school, the average FSA score in each test (Grade 4 and 7, literacy and numeracy) minus the B.C. average for that
test and year; the school score is the mean of those gaps over the latest 3 school years. Rank = position among all ranked schools."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import pandas as pd
RAW = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "data_raw")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), "..", "data", "bc-schools-fsa.json")
d = pd.read_csv(os.path.join(RAW, "fsa.csv"), dtype=str, encoding="cp1252", encoding_errors="replace")
loc = pd.read_csv(os.path.join(RAW, "locations.csv"), dtype=str, encoding="utf-8-sig")
num = lambda s: pd.to_numeric(s, errors="coerce")
for c in ["NUMBER_EXPECTED_WRITERS", "NUMBER_WRITERS", "AVG_SCORE"]:
    d[c] = num(d[c])
YEARS = sorted(d.SCHOOL_YEAR.unique()); LAST = YEARS[-1]; RANK = YEARS[-3:]
prov = d[(d.DATA_LEVEL == "Province Level") & (d.PUBLIC_OR_INDEPENDENT == "Province-Total") & (d.SUB_POPULATION == "All Students")]
P = {(r.SCHOOL_YEAR, r.GRADE, r.FSA_SKILL_CODE): r.AVG_SCORE for r in prov.itertuples()}
s = d[(d.DATA_LEVEL == "School Level") & (d.SUB_POPULATION == "All Students") & (d.AVG_SCORE > 0)].copy()
s["gap"] = [r.AVG_SCORE - P[(r.SCHOOL_YEAR, r.GRADE, r.FSA_SKILL_CODE)] for r in s.itertuples()]
L = loc.set_index("MINCODE")
VSB_FULL = ["Emily Carr", "Edith Cavell", "Seaside", "Elsie Roy", "False Creek", "Simon Fraser", "Jamieson", "Maple Grove",
            "Lord Nelson", "Norma Rose Point", "Oppenheimer", "Lord Roberts", "Sexsmith", "Crosstown"]
out = []
for sid, g in s.groupby("SCHOOL_NUMBER"):
    last = g[g.SCHOOL_YEAR == LAST]
    rk = g[g.SCHOOL_YEAR.isin(RANK)]
    if last.empty or len(rk) < 3 or sid not in L.index:
        continue
    li = L.loc[sid]
    try:
        lat, lng = float(li.LATITUDE), float(li.LONGITUDE)
    except (TypeError, ValueError):
        lat = lng = float("nan")
    if lat != lat or lng != lng:
        lat = lng = None
    name = str(li.SCHOOL_NAME).strip().replace("¿", "ʔ")
    trend = {y[:4]: round(float(gy.gap.mean())) for y, gy in g.groupby("SCHOOL_YEAR")}
    cells = {f"{r.FSA_SKILL_CODE[0]}{int(r.GRADE)}": round(r.AVG_SCORE) for r in last.itertuples()}
    lit = last[last.FSA_SKILL_CODE == "Literacy"]
    ex = int(lit.NUMBER_EXPECTED_WRITERS.sum()); wr = lit.NUMBER_WRITERS
    part = None if wr.isna().any() or ex == 0 else min(100, round(100 * wr.sum() / ex))
    first = min(trend)
    out.append(dict(
        id=sid, n=name, t="I" if str(li.PUBLIC_OR_INDEPENDENT).startswith("Ind") else "P",
        dn=li.DISTRICT_NUMBER if isinstance(li.DISTRICT_NUMBER, str) else "", d=str(li.DISTRICT_NAME) if isinstance(li.DISTRICT_NAME, str) else "",
        c=str(li.PHYSICAL_ADDRESS_CITY).strip().title(), a=str(li.STREET_ADDRESS).strip(), pc=str(li.ADDRESS_POSTAL_CODE),
        lat=None if lat is None else round(lat, 5), lng=None if lng is None else round(lng, 5),
        fi=int(li.HAS_EARLY_FRENCH_IMMERSION == "YES" or li.HAS_LATE_FRENCH_IMMERSION == "YES"), fr=int(li.HAS_PROG_FRANCOPHONE == "YES"),
        full=int(li.DISTRICT_NUMBER == "039" and any(k.lower() in name.lower() for k in VSB_FULL)),
        s=round(float(rk.gap.mean()), 1), tr=trend, cl=cells, p=part, ex=ex,
        imp=(trend[LAST[:4]] - trend[first]) if first <= YEARS[0][:4] else None))
out.sort(key=lambda o: -o["s"])
for o in out:
    o["r"] = 1 + sum(1 for x in out if x["s"] > o["s"])
N = len(out)
for o in out:
    o["pct"] = max(1, round(100 * o["r"] / N))
    o["rt"] = round(10 * (N - o["r"]) / (N - 1), 1)  # rating out of 10 from B.C. rank
import re
seen = set()
for o in out:
    b = re.sub(r"[^a-z0-9]+", "-", f'{o["n"]} {o["c"]}'.lower().replace("’", "").replace("'", "")).strip("-") or o["id"]
    if b in seen:
        b = f'{b}-{o["id"]}'
    seen.add(b); o["slug"] = b
cityrank = {}
for o in out:
    cityrank.setdefault(o["c"], []).append(o)
for c, lst in cityrank.items():
    for o in lst:
        o["cr"] = 1 + sum(1 for x in lst if x["s"] > o["s"]); o["cn"] = len(lst)
import school_rules; _ep = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "school-enrolment.json"); school_rules.apply(out, json.load(open(_ep))["schools"] if os.path.exists(_ep) else None)  # online/K-12 flags and city ranks without online schools
meta = dict(years=[y[:4] for y in YEARS], last=LAST, rankyears=RANK, n=N,
            prov={f"{k[2][0]}{int(k[1])}": round(v) for k, v in P.items() if k[0] == LAST})
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(dict(meta=meta, schools=out), open(OUT, "w"), separators=(",", ":"), ensure_ascii=False, allow_nan=False)
print(f"{N} schools, latest {LAST}, ranked on {RANK} -> {OUT}")
