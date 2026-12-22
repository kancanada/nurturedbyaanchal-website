"""Doctor and walk-in clinic finder data: turns HealthLink BC's open files into data/doctors.json.
Run by .github/workflows/doctors-refresh.yml (weekly) after it downloads, from the B.C. Data Catalogue:
  1. Walk-in Clinics in BC, hlbc_walkinclinics.csv (Open Government Licence - British Columbia)
  2. Emergency Rooms in BC, hlbc_emergencyrooms.csv (Open Government Licence - British Columbia)
  3. Hospitals in BC, hlbc_hospitals.csv (Open Government Licence - British Columbia), only to name each
     emergency department's hospital (matched on HealthLink BC's own location number, else the same address).
Usage: python3 _tools/doctors_refresh.py <walkin.csv> <er.csv> [hospitals.csv] [YYYY-MM-DD]
Added by Claude on Dec 22, 2026 (see CLAUDE-CHANGES.md).
Never add "accepting new patients", wait times, ratings or reviews: these files don't have them, and no official
source that allows reuse publishes them. Urgent and Primary Care Centres are NOT here on purpose: HealthLink BC
publishes that file as "Access Only" (no reuse without written permission), so the pages link to HealthLink BC instead."""
import csv, json, os, re, sys
from datetime import date

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "data", "doctors.json")
WALKIN_URL = "https://catalogue.data.gov.bc.ca/dataset/walk-in-clinics-in-bc"
ER_URL = "https://catalogue.data.gov.bc.ca/dataset/emergency-rooms-in-bc"
HOSP_URL = "https://catalogue.data.gov.bc.ca/dataset/hospitals-in-bc"
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
AUTHORITIES = {"Fraser Health", "Interior Health", "Island Health", "Northern Health", "Vancouver Coastal Health",
               "Providence Health Care Society", "Provincial Health Services Authority"}
CITY_FIX = {"Fort St John": "Fort St. John", "Fort St James": "Fort St. James", "100 Mile House": "100 Mile House"}


def city_name(c):
    c = re.sub(r"\s+", " ", (c or "").strip())
    c = " ".join(w if (w.isupper() and len(w) <= 3) or w[:1].isdigit() else w[:1].upper() + w[1:].lower() for w in c.split(" "))
    c = re.sub(r"\bMc([a-z])", lambda m: "Mc" + m.group(1).upper(), c)
    return CITY_FIX.get(c, c)


def phone(p):
    d = re.sub(r"\D", "", p or "")
    if len(d) == 11 and d[0] == "1":
        d = d[1:]
    return f"{d[:3]}-{d[3:6]}-{d[6:]}" if len(d) == 10 else (p or "").strip()


def website(w):
    w = (w or "").strip()
    if not w:
        return ""
    if not re.match(r"^https?://", w, re.I):
        w = "https://" + w
    return w if re.match(r"^https?://[A-Za-z0-9.-]+\.[A-Za-z]{2,}", w) else ""


def address(r):
    return re.sub(r"\s+", " ", " ".join(x for x in [r["STREET_NUMBER"], r["STREET_NAME"], r["STREET_TYPE"], r["STREET_DIRECTION"]] if x and x.strip())).strip()


def hours(text):
    """'Mon 08:00 - 17:00; Tue ...; Note that ...' -> ({'Mon': [['08:00','17:00']], ...}, 'notes')."""
    text = (text or "").strip()
    week = {}
    for d, a, b in re.findall(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+(\d{1,2}:\d\d)\s*-\s*(\d{1,2}:\d\d)", text):
        week.setdefault(d, []).append([a.zfill(5), b.zfill(5)])
    notes = re.sub(r"\b(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\s+\d{1,2}:\d\d\s*-\s*\d{1,2}:\d\d\s*;?", "", text)
    notes = re.sub(r"\s+", " ", notes).strip(" ;")
    return week, notes


def how_it_works(desc):
    """HealthLink BC's description opens with a stock sentence; keep the practical part after it."""
    d = re.sub(r"\s+", " ", desc or "").strip()
    m = re.search(r"minor illness(?:es)? and (?:or )?injur(?:y|ies)\.\s*", d)
    return d[m.end():].strip() if m and d[m.end():].strip() else d


def mode(desc):
    d = (desc or "").lower()
    if "in-person services are not available" in d or d.startswith("provides medical care by phone"):
        return "phone"
    if "walk-in service available" in d or "no appointment required" in d or "walk-in basis" in d or re.search(r"\bwalk-in or call\b", d) or "drop-in" in d:
        return "walk"
    if "no walk-in accepted" in d or "appointment required" in d or "call to schedule" in d:
        return "appt"
    return "varies"


def virtual(desc):
    d = (desc or "").lower()
    return 1 if re.search(r"by phone|phone appointment|phone or|virtual|video|telephone", d) else 0


def facility_name(r):
    """Most rows name the clinic in RG_NAME. Health authority rows don't, so use the facility name in the
    authority's own page address (for example .../medical-clinics/valemount-health-centre)."""
    org, sv = r["RG_NAME"].strip(), r["SV_NAME"].strip()
    if sv and sv not in ("Walk-in Clinic",):
        return sv
    if org in AUTHORITIES:
        m = re.search(r"/([a-z0-9-]+)/?$", r["WEBSITE"] or "")
        if m and "find-a-facility" in (r["WEBSITE"] or ""):
            return " ".join(w.capitalize() for w in m.group(1).split("-"))
        return f"{org} clinic, {city_name(r['CITY'])}"
    return org


def langs(s):
    return [x.strip() for x in (s or "").split(",") if x.strip() and x.strip() != "English"]


def coords(r):
    try:
        lat, lng = float(r["LATITUDE"]), float(r["LONGITUDE"])
    except ValueError:
        return None
    return (round(lat, 5), round(lng, 5)) if 48 < lat < 60.1 and -139.2 < lng < -114 else None


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    walk, er = load(sys.argv[1]), load(sys.argv[2])
    rest = sys.argv[3:]
    dates = [a for a in rest if re.match(r"^\d{4}-\d\d-\d\d$", a)]
    files = [a for a in rest if a not in dates]
    checked = dates[0] if dates else date.today().isoformat()
    hosp = load(files[0]) if files else []
    by_lc, by_addr, hpts = {}, {}, []
    for h in hosp:
        nm = h["SV_NAME"].strip() or h["RG_NAME"].strip()
        if not nm or nm in AUTHORITIES:
            continue
        if h["LC_REFERENCE"]:
            by_lc[h["LC_REFERENCE"]] = nm
        by_addr[(city_name(h["CITY"]), address(h).lower())] = nm
        ll = coords(h)
        if ll:
            hpts.append((ll, nm))
    if len(walk) < 80 or len(er) < 50:
        sys.exit(f"Refusing to update: only {len(walk)} walk-in rows and {len(er)} emergency rows (expected about 170 and 100).")
    clinics, seen = [], set()
    for r in walk:
        ll = coords(r)
        if not ll:
            continue
        key = (r["SL_REFERENCE"] or r["LC_REFERENCE"], r["SV_REFERENCE"])
        if key in seen:
            continue
        seen.add(key)
        wk, notes = hours(r["HOURS"])
        name = facility_name(r)
        youth = 1 if re.search(r"youth", name + " " + r["SV_DESCRIPTION"], re.I) else 0
        clinics.append({"id": r["SL_REFERENCE"] or r["LC_REFERENCE"], "n": name, "c": city_name(r["CITY"]), "a": address(r),
                        "p": (r["POSTAL_CODE"] or "").upper().strip(), "lat": ll[0], "lng": ll[1], "ph": phone(r["PHONE_NUMBER"]),
                        "w": website(r["WEBSITE"]), "m": "walk" if youth else mode(r["SV_DESCRIPTION"]), "v": virtual(r["SV_DESCRIPTION"]),
                        "y": youth, "how": how_it_works(r["SV_DESCRIPTION"]), "h": wk, "hn": notes,
                        "wc": 1 if r["WHEELCHAIR_ACCESSIBLE"].strip().upper() == "Y" else 0, "l": langs(r["LANGUAGE"])})
    ers = []
    for r in er:
        ll = coords(r)
        if not ll:
            continue
        wk, notes = hours(r["HOURS"])
        h24 = 1 if re.search(r"24 hours", r["HOURS"] or "", re.I) else 0
        org = r["RG_NAME"].strip()
        kids = 1 if re.search(r"children|pediatric|paediatric", org + " " + r["SV_NAME"], re.I) else 0
        hname = by_lc.get(r["LC_REFERENCE"]) or by_addr.get((city_name(r["CITY"]), address(r).lower()), "")
        if not hname and hpts:
            near = min(hpts, key=lambda p: abs(p[0][0] - ll[0]) + abs(p[0][1] - ll[1]))
            if abs(near[0][0] - ll[0]) < 0.0015 and abs(near[0][1] - ll[1]) < 0.002:   # same site, about 150 m
                hname = near[1]
        name = hname or (org if org not in AUTHORITIES else "")
        if kids and r["SV_NAME"].strip() not in ("Emergency Health Services", ""):
            name = r["SV_NAME"].strip() + (f" at {hname}" if hname and hname != r["SV_NAME"].strip() else "")
        ers.append({"id": r["SL_REFERENCE"] or r["LC_REFERENCE"], "n": name, "org": org, "c": city_name(r["CITY"]), "a": address(r),
                    "p": (r["POSTAL_CODE"] or "").upper().strip(), "lat": ll[0], "lng": ll[1], "ph": phone(r["PHONE_NUMBER"]),
                    "w": website(r["WEBSITE"]), "named": 1 if hname else 0, "h24": h24, "h": wk, "hn": "" if h24 else (notes if (wk or notes) else ""), "k": kids})
    clinics.sort(key=lambda c: (c["c"], c["n"]))
    ers.sort(key=lambda c: (c["c"], c["n"]))
    meta = {"checked": checked, "walkin_url": WALKIN_URL, "er_url": ER_URL, "hosp_url": HOSP_URL if hosp else "", "clinics": len(clinics), "ers": len(ers)}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({"meta": meta, "clinics": clinics, "ers": ers}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(f"doctors.json: {len(clinics)} clinics, {len(ers)} emergency departments, checked {checked}")


if __name__ == "__main__":
    main()
