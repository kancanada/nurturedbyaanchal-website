"""School size and grades from the B.C. Data Catalogue dataset "BC Schools - Student Enrolment and FTE by Grade"
(Open Government Licence - British Columbia). Writes data/school-enrolment.json for the latest school year.
Usage: python3 _tools/schools_enrol.py [path/to/student_enrolment.csv]  (downloads the file when no path is given)"""
import csv, io, json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = "https://catalogue.data.gov.bc.ca/api/3/action/package_show?id=bc-schools-student-enrolment-and-fte-by-grade"
PAGE = "https://catalogue.data.gov.bc.ca/dataset/bc-schools-student-enrolment-and-fte-by-grade"
ORDER = ["K"] + [f"{i}" for i in range(1, 13)]


def fetch():
    res = json.load(urllib.request.urlopen(PKG, timeout=60))["result"]["resources"]
    url = next(r["url"] for r in res if r["format"].lower() == "csv" and "2020/21" in r["name"])
    return urllib.request.urlopen(url, timeout=300).read().decode("latin-1")


def main():
    text = open(sys.argv[1], encoding="latin-1").read() if len(sys.argv) > 1 else fetch()
    rows = [r for r in csv.DictReader(io.StringIO(text)) if r["DATA_LEVEL"] == "School Level"]
    year = max(r["SCHOOL_YEAR"] for r in rows)
    out = {}
    for r in rows:
        if r["SCHOOL_YEAR"] != year:
            continue
        o = out.setdefault(r["SCHOOL_NUMBER"], {"g": set(), "ft": r["FACILITY_TYPE"]})
        g, n = r["GRADE"], r["TOTAL_ENROLMENT"].strip()
        if g == "All Grades":
            o["en"] = int(n) if n.isdigit() else None          # "Msk" = masked by the province for privacy
        elif n and n != "0":
            if g in ("KF", "KH", "All Kindergarten"): o["g"].add("K")
            elif g.isdigit(): o["g"].add(str(int(g)))
    for o in out.values():
        gs = sorted(o.pop("g"), key=ORDER.index)
        o["gr"] = (f"{gs[0]} to {gs[-1]}" if len(gs) > 1 else gs[0]) if gs else None
    meta = {"year": year, "source": "BC Schools - Student Enrolment and FTE by Grade", "url": PAGE, "licence": "Open Government Licence - British Columbia"}
    json.dump({"meta": meta, "schools": out}, open(os.path.join(ROOT, "data", "school-enrolment.json"), "w"), separators=(",", ":"))
    print(year, len(out), "schools")


if __name__ == "__main__":
    main()
