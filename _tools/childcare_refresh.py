"""Childcare finder data: turns B.C.'s open child care files into data/childcare.json.
Run by .github/workflows/childcare-refresh.yml (weekly) after it downloads:
  1. Child Care Map Data, childcare_locations.csv (B.C. Data Catalogue, Open Government Licence - British Columbia)
  2. The $10 a Day ChildCareBC centres list page on gov.bc.ca (names and licensed spaces only)
Usage: python3 _tools/childcare_refresh.py <childcare_locations.csv> <ten-a-day.html> [YYYY-MM-DD]
Added by Claude on Dec 22, 2026 (see CLAUDE-CHANGES.md). Never add fees, vacancies, ratings or reviews:
the files don't have them (vacancy flags are old self-reports, so we leave them out on purpose)."""
import csv, html, json, os, re, sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "data", "childcare.json")
CSV_URL = "https://catalogue.data.gov.bc.ca/dataset/child-care-map-data"
TEN_URL = "https://www2.gov.bc.ca/gov/content/family-social-supports/caring-for-young-children/childcarebc-programs/10-a-day-childcarebc-centres/10-a-day-centres-list"

SMALL = {"and", "of", "the", "for", "in", "at", "de", "la", "le", "on", "a"}
UPPER = {"ymca": "YMCA", "ywca": "YWCA", "ii": "II", "iii": "III", "iv": "IV", "ece": "ECE", "osc": "OSC", "gdc": "GDC", "bc": "BC",
         "ubc": "UBC", "sfu": "SFU", "ltd": "Ltd", "inc": "Inc", "nsnh": "NSNH", "abc": "ABC", "cnh": "CNH"}


def tidy(n):
    """The source writes some names oddly ("mcgregor", "Northside ymca", "Centre Ii"); fix only the casing."""
    out = []
    for i, w in enumerate(re.split(r"(\s+)", n.strip())):
        if not w.strip():
            out.append(w); continue
        lw = w.lower()
        core = re.sub(r"[^a-z]", "", lw)
        if core in UPPER:
            w = re.sub(core, UPPER[core], lw, count=1, flags=re.I)
        elif lw.startswith("mc") and len(lw) > 3 and lw[2].isalpha():
            w = "Mc" + lw[2].upper() + lw[3:]
        elif w.islower() and (i == 0 or core not in SMALL):
            w = w[0].upper() + w[1:]
        out.append(w)
    s = "".join(out)
    s = re.sub(r"(\d)(St|Nd|Rd|Th)\b", lambda m: m.group(1) + m.group(2).lower(), s)   # 6Th -> 6th
    return re.sub(r"\s+", " ", s)


# spellings in the source files that mean the same place
CITY_FIX = {"Bunaby": "Burnaby", "Langely": "Langley", "New Westminister": "New Westminster", "New Westmister": "New Westminster",
            "Fort St James": "Fort St. James", "Fort St John": "Fort St. John", "For St.john": "Fort St. John", "Darcy": "D'arcy",
            "Brittania Beach": "Britannia Beach", "Mcbride": "McBride", "Port Mcneill": "Port McNeill"}


def city_name(c):
    c = re.sub(r"\s+", " ", c.strip())
    c = " ".join(w if w.isupper() and len(w) <= 3 else w[:1].upper() + w[1:].lower() for w in c.split(" "))
    return CITY_FIX.get(c, c)


def norm(n):
    n = html.unescape(n).lower().replace("&", " and ")
    n = re.sub(r"\(.*?\)", " ", n)
    n = re.sub(r"[^a-z0-9 ]", " ", n)
    stop = {"the", "and", "child", "care", "childcare", "centre", "center", "society", "ltd", "inc", "daycare", "day", "early", "learning", "program", "of", "s"}
    return {w for w in n.split() if w not in stop}


# Each health authority's current public inspection reports page, checked by hand on Dec 22, 2026.
# The province's file carries old links (inspections.vcha.ca no longer answers), so every link is mapped to its
# authority's page here; a link we can't place is dropped rather than shown dead. Check these once a year.
AUTHORITY = [
    (r"vcha?\.ca|vch\.ca", "https://inspections.vch.ca/"),                                            # Vancouver Coastal Health
    (r"/fha/|/FHA/", "https://www.healthspace.ca/fha/childcare"),                                       # Fraser Health
    (r"viha|island-health|islandhealth", "https://inspections.myhealthdepartment.com/island-health/program-ccfl"),  # Island Health
    (r"interiorhealth", "https://hedgehogportal.interiorhealth.ca/ChildCare/Map"),                    # Interior Health
    (r"/NHA/|northernhealth", "https://www.healthspace.ca/Clients/NHA/NHA_Website.nsf/CCFL-Frameset"),  # Northern Health
]


def authority_page(url):
    for pat, page in AUTHORITY:
        if url and re.search(pat, url, re.I):
            return page
    return ""


def ten_a_day(path):
    """Rows of the gov.bc.ca list: city, facility, operator type, spaces by age."""
    h = open(path, encoding="utf-8", errors="replace").read()
    rows, city = [], None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", h, re.S):
        cells = re.findall(r"<(t[hd])([^>]*)>(.*?)</t[hd]>", tr, re.S)
        text = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
        if len(cells) == 1 and 'colspan' in cells[0][1]:
            city = text(cells[0][2]) or city; continue      # a blank header row keeps the city above it
        if len(cells) >= 3 and text(cells[0][2]) and text(cells[0][2]).lower() != "location":
            city = text(cells[0][2])                         # some rows name their own city in the first cell
        if len(cells) < 3 or not city:
            continue
        ps = [text(p) for p in re.findall(r"<p[^>]*>(.*?)</p>", cells[1][2], re.S)] or [text(cells[1][2])]
        ps = [p for p in ps if p]
        if not ps or ps[0].lower() == "facility":
            continue
        name = ps[0]
        op = next((p.strip("()") for p in ps[1:] if p.startswith("(")), "")
        sp = {}
        for num, lab in re.findall(r"(\d+)\s*\(([^)]+)\)", text(cells[2][2])):
            sp[lab.strip()] = sp.get(lab.strip(), 0) + int(num)
        rows.append({"city": city_name(city), "n": name, "op": op, "sp": sp})
    return rows


AGE_OF = {"Under 36 Months": "u3", "Age 3-5 Years": "35", "School Age": "sa", "Preschool": "pre", "In Home Multi Age": "mx", "Multi-Age": "mx", "Multi Age": "mx"}


def main(csv_path, ten_path, when):
    rows = list(csv.DictReader(open(csv_path, encoding="utf-8-sig")))
    out, seen = [], set()
    for r in rows:
        if r.get("IS_DUPLICATE") == "Y":
            continue
        try:
            lat, lng = float(r["LATITUDE"]), float(r["LONGITUDE"])
        except ValueError:
            continue
        key = (r["NAME"].strip().lower(), r["ADDRESS_1"].strip().lower())
        if key in seen:
            continue
        seen.add(key)
        fam = r["SERVICE_TYPE_CD"].strip() == "Licensed Family"
        ag = [code for col, code in (("SRVC_UNDER36_YN", "u3"), ("SRVC_30MOS_5YRS_YN", "35"), ("SRVC_LICPRE_YN", "pre"),
                                      ("SRVC_OOS_KINDER_YN", "sa"), ("SRVC_OOS_GR1_AGE12_YN", "sa")) if r.get(col) == "Y"]
        web = r["WEBSITE"].strip()
        if web and not re.match(r"https?://", web):
            web = "https://" + web
        insp = r["HA_FAC_INSPEC_RPTS"].strip()
        item = {"id": int(r["FAC_PARTY_ID"]), "n": tidy(r["NAME"]), "t": "F" if fam else "G", "c": city_name(r["CITY"]),
                # A family child care runs in the provider's own home: no street address, map spot rounded to about 1 km.
                "a": "" if fam else re.sub(r"\s+", " ", (r["ADDRESS_1"] + " " + r["ADDRESS_2"]).strip()),
                "p": (r["POSTAL_CODE"].strip()[:3] if fam else r["POSTAL_CODE"].strip()),
                "lat": round(lat, 2 if fam else 5), "lng": round(lng, 2 if fam else 5),
                "ph": r["PHONE"].strip(), "f": 1 if r.get("IS_CCFRI_AUTH") == "Y" else 0}
        if web and re.match(r"https?://[\w.-]+\.\w+", web):
            item["w"] = web
        if authority_page(insp):
            item["r"] = authority_page(insp)
        if ag:
            item["ag"] = sorted(set(ag))
        out.append(item)
    # listings with no link: use the health authority that the other listings in the same city point to
    from collections import Counter
    city_r = {}
    for it in out:
        if it.get("r"):
            city_r.setdefault(it["c"], Counter())[it["r"]] += 1
    for it in out:
        if not it.get("r") and it["c"] in city_r:
            page, n = city_r[it["c"]].most_common(1)[0]
            if n >= 0.8 * sum(city_r[it["c"]].values()):     # only where the city clearly belongs to one authority
                it["r"] = page
    # match the $10 a Day list to the map data: same city, and the names share most of their words
    ten = ten_a_day(ten_path)
    bycity = {}
    for it in out:
        bycity.setdefault(it["c"], []).append(it)
    unmatched = []
    for t in ten:
        tn = norm(t["n"])
        best, score = None, 0
        home = bool(t["sp"]) and set(t["sp"]) <= {"In Home Multi Age", "Family"}
        for it in bycity.get(t["city"], []):
            if (it["t"] == "F") != home:      # a centre on the list only matches a group centre in the map data
                continue
            inn = norm(it["n"])
            if not tn or not inn:
                continue
            s = len(tn & inn) / len(tn | inn)
            if s > score:
                best, score = it, s
        ages = sorted({AGE_OF.get(k, "mx") for k in t["sp"]})
        if best is not None and score >= 0.6 and "d" not in best:
            best["d"] = {AGE_OF.get(k, k): v for k, v in t["sp"].items()} or 1
            best["ag"] = sorted(set(best.get("ag", [])) | set(ages))
            if t["op"]:
                best["o"] = t["op"]
        else:
            unmatched.append({"n": t["n"], "c": t["city"], "o": t["op"], "d": {AGE_OF.get(k, k): v for k, v in t["sp"].items()}})
    out.sort(key=lambda x: (x["c"], re.sub(r"^[^A-Za-z0-9]+", "", x["n"]).lower()))
    meta = {"checked": when, "n": len(out), "ten": len(ten), "ten_matched": len(ten) - len(unmatched),
            "csv_url": CSV_URL, "ten_url": TEN_URL}
    m = re.search(r"Last updated on ([A-Z][a-z]+ \d{1,2}, \d{4})", open(ten_path, encoding="utf-8", errors="replace").read())
    if m:
        meta["ten_updated"] = m.group(1)
    if len(out) < 3000:     # a broken download must never empty the finder
        sys.exit(f"only {len(out)} rows read; keeping the old data")
    json.dump({"meta": meta, "centres": out, "ten_unmatched": unmatched}, open(OUT, "w"), separators=(",", ":"), ensure_ascii=False)
    print(f"{len(out)} centres, {meta['ten_matched']} of {len(ten)} $10 a Day centres matched -> data/childcare.json")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else date.today().isoformat())
