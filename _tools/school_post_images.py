"""Draws the maps and charts for the school posts (Claude, Dec 24, 2026). Our own drawings, from our own data.
Run by hand after the yearly FSA refresh or a price update: python3 _tools/school_post_images.py
Neighbourhood shapes: City of Vancouver local areas (Open Government Licence - Vancouver)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
import school_areas as A, school_stats as ST, schools_neighbourhoods as NB

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images", "schools"); os.makedirs(OUT, exist_ok=True)
S = 2
BG, INK, MUT, GRID = (250, 250, 246), (20, 20, 20), (84, 84, 80), (222, 222, 214)
COL = {"wa": (23, 92, 148), "a": (118, 173, 209), "av": (205, 205, 197), "b": (232, 181, 137), "wb": (190, 104, 52)}
NAME = [("wa", "Well above"), ("a", "Above"), ("av", "About average"), ("b", "Below"), ("wb", "Well below")]
band = lambda v: "wa" if v >= 40 else "a" if v >= 15 else "av" if v >= -14.999 else "b" if v >= -39.999 else "wb"
_f = {}
def F(sz, bold=False):
    return _f.setdefault((sz, bold), ImageFont.truetype(os.path.join(ROOT, "_tools/fonts", "Poppins-Bold.ttf" if bold else "Poppins-Medium.ttf"), sz * S))


class Pic:
    def __init__(s, w, h):
        s.w, s.h = w, h; s.im = Image.new("RGB", (w * S, h * S), BG); s.d = ImageDraw.Draw(s.im)
    def t(s, x, y, txt, sz, fill=INK, bold=False, a="la", halo=0):
        s.d.text((x * S, y * S), txt, font=F(sz, bold), fill=fill, anchor=a, stroke_width=halo * S, stroke_fill=BG)
    def dot(s, x, y, r, fill, ring=2):
        for q, c in ((r + ring, BG), (r, fill)):
            s.d.ellipse([(x - q) * S, (y - q) * S, (x + q) * S, (y + q) * S], fill=c)
    def bar(s, x0, y0, x1, y1, fill, r=4):
        s.d.rounded_rectangle([min(x0, x1) * S, y0 * S, max(x0, x1) * S, y1 * S], r * S, fill=fill)
    def line(s, x0, y0, x1, y1, fill=GRID, w=1):
        s.d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, width=w * S)
    def save(s, n):
        s.im.resize((s.w, s.h), Image.LANCZOS).save(os.path.join(OUT, n), quality=88, optimize=True, progressive=True); print(n, s.w, s.h)
    def legend(s, y, square=False, items=NAME):
        x = 48
        for k, n in items:
            if square: s.bar(x, y - 13, x + 28, y + 13, COL[k])
            else: s.dot(x + 13, y, 13, COL[k])
            s.t(x + 38, y, n, 25, a="lm"); x += 38 + s.d.textlength(n, font=F(25)) / S + 30


def metro_map():
    p = Pic(1200, 1215)
    p.t(48, 36, "Metro Vancouver's public", 50, bold=True); p.t(48, 96, "elementary schools, on one map", 50, bold=True)
    p.t(48, 172, "Each dot is a school. Colour: its reading and math", 28, MUT); p.t(48, 210, "scores against the B.C. average, 2023-24 to 2025-26.", 28, MUT)
    p.legend(276)
    x0, x1, y0, y1 = -123.30, -122.42, 49.0, 49.385
    k = 1200 / (x1 - x0); ky = k / math.cos(math.radians(49.2)); top = 330
    xy = lambda lng, lat: ((lng - x0) * k, top + (y1 - lat) * ky)
    pts = [s for s in ST.D["schools"] if A.usable(s) and A.area(s) in A.PRICES and s.get("lat")]
    for s in sorted(pts, key=lambda s: abs(s["s"])):
        p.dot(*xy(s["lng"], s["lat"]), 9.5, COL[band(s["s"])])
    for n, lng, lat in (("West Vancouver", -123.172, 49.378), ("North Vancouver", -122.93, 49.378), ("Vancouver", -123.225, 49.302), ("Burnaby", -122.985, 49.299),
                        ("Richmond", -123.165, 49.112), ("Delta", -123.075, 49.045), ("Surrey", -122.737, 49.142), ("South Surrey", -122.80, 49.083), ("Langley", -122.62, 49.196),
                        ("New West", -123.012, 49.187), ("Coquitlam", -122.80, 49.318), ("Maple Ridge", -122.575, 49.262)):
        X, Y = xy(lng, lat); p.t(X, Y, n, 30, bold=True, a="mm", halo=4)
    p.t(48, 1180, "Data: B.C. Ministry of Education and Child Care (OGL-BC). nurturedbyaanchal.com", 21, MUT, a="lm")
    p.save("metro-vancouver-elementary-schools-map.jpg")


def hood_map():
    p = Pic(1200, 1250)
    p.t(48, 36, "Vancouver neighbourhoods", 52, bold=True); p.t(48, 98, "by public elementary scores", 52, bold=True)
    p.t(48, 174, "Points above or below the B.C. average in reading and", 28, MUT); p.t(48, 212, "math, 2023-24 to 2025-26. Catchment schools only.", 28, MUT)
    p.legend(276, square=True)
    feats = NB.areas(); H = dict(A.hoods())
    polys = lambda g: [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    P = [q for f in feats for q in polys(f["geometry"])]
    lng = [a[0] for q in P for a in q[0]]; lat = [a[1] for q in P for a in q[0]]
    k = 1130 / (max(lng) - min(lng)); ky = k / math.cos(math.radians(49.25)); top = 330
    xy = lambda a: (35 + (a[0] - min(lng)) * k, top + (max(lat) - a[1]) * ky)
    short = {"Dunbar-Southlands": "Dunbar-|Southlands", "Kensington-Cedar Cottage": "Kensington-|Cedar Cottage", "Renfrew-Collingwood": "Renfrew-|Collingwood", "Victoria-Fraserview": "Victoria-|Fraserview",
             "Grandview-Woodland": "Grandview-|Woodland", "Hastings-Sunrise": "Hastings-|Sunrise", "West Point Grey": "West|Point Grey", "Arbutus Ridge": "Arbutus|Ridge", "South Cambie": "South|Cambie",
             "Mount Pleasant": "Mount|Pleasant", "Riley Park": "Riley|Park"}
    off = {"Dunbar-Southlands": (22, -70), "South Cambie": (2, -34), "Shaughnessy": (1, 44), "West End": (18, 6), "Downtown": (-6, 8), "Kerrisdale": (0, -10), "Marpole": (-10, 0), "Kitsilano": (0, -4)}
    for f in feats:
        c = COL[band(H[f["properties"]["name"]]["avg"])]
        for q in polys(f["geometry"]):
            pts = [tuple(v * S for v in xy(a)) for a in q[0]]
            p.d.polygon(pts, fill=c); p.d.line(pts + [pts[0]], fill=BG, width=4 * S, joint="curve")
    for f in feats:
        n = f["properties"]["name"]; r = max(polys(f["geometry"]), key=lambda q: len(q[0]))[0]
        a = sum(u[0] * v[1] - v[0] * u[1] for u, v in zip(r, r[1:])) / 2
        cx = sum((u[0] + v[0]) * (u[0] * v[1] - v[0] * u[1]) for u, v in zip(r, r[1:])) / (6 * a)
        cy = sum((u[1] + v[1]) * (u[0] * v[1] - v[0] * u[1]) for u, v in zip(r, r[1:])) / (6 * a)
        X, Y = xy((cx, cy)); dx, dy = off.get(n, (0, 0)); X += dx; Y += dy
        b = band(H[n]["avg"]); ink = (255, 255, 255) if b in ("wa", "wb") else INK
        ls = short.get(n, n).split("|"); h = 34 + 23 * len(ls); y = Y - h / 2
        p.t(X, y, f'{H[n]["avg"]:+.0f}'.replace("-", "\u2212") if round(H[n]["avg"]) else "0", 26 if n == "South Cambie" else 33, ink, True, "ma")
        for i, l in enumerate(ls): p.t(X, y + 40 + i * 23, l, 15 if n == "South Cambie" else 18 if n in ("Shaughnessy", "Strathcona", "Grandview-Woodland") else 20, ink, a="ma")
    p.t(48, 1178, "Neighbourhoods with one or two schools can swing from year to year.", 23, MUT, a="lm")
    p.t(48, 1214, "Data: B.C. education ministry (OGL-BC); City of Vancouver local areas. nurturedbyaanchal.com", 20, MUT, a="lm")
    p.save("vancouver-neighbourhoods-elementary-scores-map.jpg")


def price_chart():
    p = Pic(1200, 1130); L, R, T, B = 120, 1160, 250, 985
    p.t(48, 36, "School scores and the price", 52, bold=True); p.t(48, 98, "of a typical townhouse", 52, bold=True)
    p.t(48, 176, "Up is higher scores. Left is a lower price.", 30, MUT)
    X = lambda v: L + (v - 620000) / (1330000 - 620000) * (R - L); Y = lambda v: B - (v + 45) / 90 * (B - T)
    for v in (-40, -20, 0, 20, 40):
        p.line(L, Y(v), R, Y(v), (150, 150, 144) if v == 0 else GRID, 2 if v == 0 else 1)
        p.t(L - 14, Y(v), f"{v:+d}".replace("-", "\u2212") if v else "0", 26, MUT, a="rm")
    p.t(R, Y(0) - 8, "B.C. average", 24, MUT, a="rs")
    for v in (700, 800, 900, 1000, 1100, 1200, 1300):
        p.t(X(v * 1000), B + 16, f"${v}K" if v < 1000 else f"${v/1000:.1f}M", 26, MUT, a="ma")
    lab = {"Vancouver, west side": ("Vancouver west side", "rs", -16, -10), "Richmond": ("Richmond", "ls", 18, 6), "Burnaby North": ("Burnaby North", "rs", -18, 6), "Burnaby South": ("Burnaby South", "ls", 18, 8),
           "North Vancouver": ("North Vancouver", "rs", -16, -12), "South Surrey and White Rock": ("South Surrey", "rs", -18, 8), "New Westminster": ("New Westminster", "rs", -18, -4), "Vancouver, east side": ("Vancouver east side", "ls", 18, 8),
           "Burnaby East": ("Burnaby East", "ms", 0, 42), "Port Moody": ("Port Moody", "ls", 4, -20), "Coquitlam": ("Coquitlam", "ls", 16, 22), "Port Coquitlam": ("Port Coquitlam", "ls", 18, 8), "Langley": ("Langley", "rs", -18, 8),
           "Tsawwassen": ("Tsawwassen", "ls", 18, 6), "Ladner": ("Ladner", "ls", 18, 12), "North Delta": ("North Delta", "rs", -18, 10), "Pitt Meadows": ("Pitt Meadows", "ls", 0, 40), "Maple Ridge": ("Maple Ridge", "ms", 10, -20),
           "Surrey, north of South Surrey": ("Rest of Surrey", "ls", 18, 12)}
    good = {"Burnaby North", "Burnaby South", "South Surrey and White Rock"}
    M = [(k, r) for k, r in A.metro() if A.PRICES[k][0]]
    for k, r in M: p.dot(X(A.PRICES[k][0]), Y(r["avg"]), 12, COL["wa"] if k in good else (140, 150, 150))
    for k, r in M:
        n, a, dx, dy = lab[k]; p.t(X(A.PRICES[k][0]) + dx, Y(r["avg"]) + dy, n, 26, INK if k in good else (60, 60, 58), k in good, a, 3)
    p.t(L, 1062, f"Townhouse benchmark, {A.PRICE_MONTH}. West Vancouver has no townhouse benchmark.", 23, MUT, a="lm")
    p.t(L, 1096, "Data: B.C. education ministry; GVR and FVREB. nurturedbyaanchal.com", 21, MUT, a="lm")
    p.save("metro-vancouver-school-scores-vs-townhouse-price.jpg")


def district_chart():
    rows = [r for r in ST.districts() if f'{r["dn"]:03d}' in A.GRAD]
    p = Pic(1200, 1240)
    p.t(48, 36, "Two ways to compare school", 52, bold=True); p.t(48, 98, "districts in Metro Vancouver", 52, bold=True)
    p.t(640, 196, "Grade 4 and 7 tests", 28, INK, True, "ma"); p.t(640, 232, "points vs B.C. average", 24, MUT, a="ma")
    p.t(1040, 196, "Graduate in 6 years", 28, INK, True, "ma"); p.t(1040, 232, "2024/25", 24, MUT, a="ma")
    z = 540; sc = 2.55; top = 290; h = 76
    for i, r in enumerate(rows):
        y = top + i * h; nm = r["name"].replace("Maple Ridge-Pitt Meadows", "Maple Ridge-Pitt M.")
        p.t(48, y + 24, nm, 29, a="lm"); w = r["avg"] * sc
        if abs(w) > 3: p.bar(z, y + 4, z + w, y + 44, COL["wa"] if w > 0 else COL["wb"])
        v = round(r["avg"]); p.t(z + (max(w, 3) + 12 if w > -3 else 12), y + 24, (f"{v:+d}".replace("-", "\u2212") if v else "0"), 28, INK, True, "lm")
        g = A.GRAD[f'{r["dn"]:03d}']; p.bar(880, y + 16, 1080, y + 32, GRID, 8); p.bar(880, y + 16, 880 + 2 * g, y + 32, COL["a"], 8)
        p.t(1100, y + 24, f"{g}%", 28, INK, True, "lm")
    p.line(z, top - 6, z, top + h * len(rows) - 20, (150, 150, 144), 2)
    p.t(48, 1156, "Tests: three-year average of public elementary schools, 2023-24 to 2025-26.", 23, MUT, a="lm")
    p.t(48, 1194, "Data: B.C. Ministry of Education and Child Care (OGL-BC). nurturedbyaanchal.com", 21, MUT, a="lm")
    p.save("metro-vancouver-school-districts-tests-and-graduation.jpg")


if __name__ == "__main__":
    metro_map(); hood_map(); price_chart(); district_chart()
