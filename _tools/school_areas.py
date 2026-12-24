"""Metro Vancouver areas and Vancouver neighbourhoods, scored from our own FSA data (Claude, Dec 24, 2026).
Used by blog_schools.py, news_specials.py and school_post_images.py. The school numbers refresh with data/bc-schools-fsa.json.
The outside figures below are typed in with their date. Refresh them by hand, and change the date with them:
  PRICES     MLS HPI benchmark prices, November 2026 (Greater Vancouver REALTORS and Fraser Valley Real Estate Board reports)
  GRAD       six-year completion rate, B.C. residents, 2024/25 (studentsuccess.gov.bc.ca, one page per district)
  PLACED     Vancouver catchment kindergarten applicants placed at another school, as of March 16, 2026 (VSB open data PDF)"""
import collections
import school_stats as ST
import schools_neighbourhoods as NB

PRICE_MONTH = "November 2026"
ABOVE, AVERAGE = 15, -14.999        # same cut-offs as BANDS in school_rules.py
WEST_SIDE = {"West Point Grey", "Dunbar-Southlands", "Kitsilano", "Arbutus Ridge", "Kerrisdale", "Shaughnessy", "Fairview",
             "South Cambie", "Oakridge", "Marpole", "West End", "Downtown"}
# area: (townhouse, detached house); None = no benchmark published
PRICES = {
    "West Vancouver": (None, 2861500), "Vancouver, west side": (1271000, 2885400), "Richmond": (977500, 1795700),
    "Burnaby North": (864200, 1776400), "North Vancouver": (1201600, 2051600), "Burnaby South": (881800, 1858000),
    "South Surrey and White Rock": (826600, 1605500), "New Westminster": (851200, 1331600), "Vancouver, east side": (1000300, 1614600),
    "Burnaby East": (809400, 1664100), "Port Moody": (895900, 1917000), "Coquitlam": (944400, 1566500), "Port Coquitlam": (846000, 1256300),
    "Langley": (782800, 1426000), "Tsawwassen": (879500, 1430900), "Ladner": (904300, 1216300), "North Delta": (863100, 1173900),
    "Pitt Meadows": (742500, 1156900), "Maple Ridge": (671200, 1135900), "Surrey, north of South Surrey": (724000, 1272800)}
GRAD = {"045": 100, "038": 99, "044": 98, "037": 98, "043": 97, "035": 97, "042": 97, "041": 95, "036": 94, "039": 93, "040": 91}
CITY_PAGE = {"Vancouver, west side": "vancouver", "Vancouver, east side": "vancouver", "Burnaby North": "burnaby", "Burnaby South": "burnaby",
             "Burnaby East": "burnaby", "South Surrey and White Rock": "surrey", "Surrey, north of South Surrey": "surrey",
             "North Delta": "delta", "Ladner": "delta", "Tsawwassen": "delta"}
PLACED = {"Bayview": 7, "Brock": 10, "Graham Bruce": 1, "Crosstown": 11, "Cunningham": 10, "Dickens": 13, "False Creek": 9, "Franklin": 3,
          "Simon Fraser": 12, "Gordon": 3, "Grenfell": 6, "Henderson": 12, "Jamieson": 2, "Kitchener": 6, "Lloyd George": 3, "A R Lord": 7,
          "Maccorkindale": 11, "Mackenzie": 4, "Maquinna": 8, "McKechnie": 3, "Lord Nelson": 8, "Oppenheimer": 8, "Sexsmith": 10,
          "James Cook": 2, "Seaside": 15}      # Seaside has no FSA results yet, so it has no page here
PLACED_ROWS = 71
CHOICE = ("Ecole Bilingue", "Jules Quesnel", "Tennyson", "Tyee")     # not on the VSB list of catchment kindergarten spots
_HOOD = {s["id"]: f["properties"]["name"] for f in NB.areas() for s in NB.schools_in(f, ST.D["schools"])}


def usable(s):
    """Public, not online, not francophone (CSF has no catchments of this kind), 20+ students expected to write."""
    return s["t"] == "P" and not s.get("ol") and s.get("dn") != "093" and s["ex"] >= ST.SMALL


def area(s):
    c, p = s["c"], (s["pc"] or "")[:3]
    if c == "Vancouver":
        h = _HOOD.get(s["id"])            # none = the two UBC schools, on the west side
        return "Vancouver, west side" if h is None or h in WEST_SIDE else "Vancouver, east side"
    if c == "Burnaby":
        return "Burnaby North" if p in ("V5A", "V5B", "V5C") else "Burnaby East" if p == "V3N" else "Burnaby South"
    if c == "Delta":
        return "North Delta" if p in ("V4C", "V4E") else "Ladner" if p == "V4K" else "Tsawwassen"
    if c in ("Surrey", "White Rock"):
        return "South Surrey and White Rock" if p in ("V4A", "V4B", "V4P", "V3Z") else "Surrey, north of South Surrey"
    return "Langley" if c == "Aldergrove" else c


def summary(xs):
    w = sum(x["ex"] for x in xs)
    return dict(n=len(xs), avg=sum(x["s"] * x["ex"] for x in xs) / w, above=sum(x["s"] >= ABOVE for x in xs),
                ok=sum(x["s"] >= AVERAGE for x in xs), best=max(xs, key=lambda x: x["s"]), schools=sorted(xs, key=lambda x: -x["s"]))


def metro():
    g = collections.defaultdict(list)
    for s in ST.D["schools"]:
        if usable(s) and area(s) in PRICES:
            g[area(s)].append(s)
    return sorted(((k, summary(v)) for k, v in g.items()), key=lambda r: -r[1]["avg"])


def surrey_northeast():
    """Fleetwood, Fraser Heights and nearby: postal codes starting V4N."""
    return summary([s for s in ST.D["schools"] if usable(s) and s["c"] == "Surrey" and (s["pc"] or "").startswith("V4N")])


def placed(s):
    return next((n for k, n in PLACED.items() if k in s["n"]), 0) if s["c"] == "Vancouver" else 0


def hoods():
    g = collections.defaultdict(list)
    for s in ST.D["schools"]:
        if usable(s) and s["id"] in _HOOD and not any(k in s["n"] for k in CHOICE):
            g[_HOOD[s["id"]]].append(s)
    return sorted(((k, dict(summary(v), placed=[(s, placed(s)) for s in v if placed(s)])) for k, v in g.items()), key=lambda r: -r[1]["avg"])


if __name__ == "__main__":
    for k, r in metro(): print(f'{k:32}{r["avg"]:+7.1f} {r["above"]:3}/{r["ok"]}/{r["n"]}  {r["best"]["n"]} {r["best"]["rt"]}')
    r = surrey_northeast(); print("V4N", round(r["avg"], 1), r["above"], r["ok"], r["n"])
    print()
    for k, r in hoods(): print(f'{k:28}{r["avg"]:+7.1f} {r["above"]}/{r["ok"]}/{r["n"]}  {r["best"]["n"]} {r["best"]["rt"]}  placed', [(s["n"], n) for s, n in r["placed"]])
    print(sum(PLACED.values()), len(PLACED), sum(n for _, r in hoods() for _, n in r["placed"]))
