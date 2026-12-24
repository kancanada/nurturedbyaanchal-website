"""Vancouver neighbourhood school pages: /schools/vancouver/{neighbourhood}/ (Schools Brief 3, item 3).
Neighbourhoods are the City of Vancouver's 22 local areas (Open Government Licence - Vancouver).
Each page lists the elementary schools inside the area, a map loaded on tap, care from our data and the tips invite."""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AREAS = os.path.join(ROOT, "data", "catchments", "vancouver-local-areas.geojson")
VSB_LOCATOR = "https://www.vsb.bc.ca/your-school-catchment"


def _in_ring(x, y, ring):
    ins = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            ins = not ins
        j = i
    return ins


def _inside(lng, lat, geom):
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    return any(_in_ring(lng, lat, p[0]) and not any(_in_ring(lng, lat, h) for h in p[1:]) for p in polys)


def slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def areas():
    if not os.path.exists(AREAS):
        return []
    return sorted(json.load(open(AREAS))["features"], key=lambda f: f["properties"]["name"])


def schools_in(feature, schools):
    return [s for s in schools if s["c"] == "Vancouver" and s.get("lat") is not None and not s.get("ol") and _inside(s["lng"], s["lat"], feature["geometry"])]


def page(feature, schools, H):
    """H: helpers from schools_page (rt, surl, care, programs, RULES, remind_html, RATING_NOTE, BASIS, NEXT, crumbs, META, EN)."""
    name = feature["properties"]["name"]
    lst = sorted(schools_in(feature, schools), key=lambda s: (s["t"] != "P", not H.RULES.top_ok(s), -s["s"]))
    pub = [s for s in lst if s["t"] == "P"]
    rows = []
    for s in lst:
        cr = H.care(s)
        e = H.EN.get(s["id"]) or {}
        rows.append(f'<tr><td><a href="{H.surl(s)}">{html.escape(s["n"])}</a><span class="sr-sub">{"Independent" if s["t"] == "I" else "Public"}'
                    f'{" · French immersion" if s["fi"] else ""}{" · " + format(e["en"], ",") + " students" if e.get("en") else ""}</span></td>'
                    f'<td class="sr-num"><b>{H.rt(s)}</b></td><td>{cr or "Ask the school"}</td></tr>')
    table = ('<div class="tbl-scroll" role="region" aria-label="Schools" tabindex="0"><table class="sr-table"><thead><tr><th>School</th><th>Rating</th><th>Before and after school care</th></tr></thead><tbody>'
             + "".join(rows) + "</tbody></table></div>") if rows else "<p>No elementary schools with test results are inside this neighbourhood's boundary.</p>"
    top = next((s for s in pub if H.RULES.top_ok(s)), None)
    pts = [[s["lat"], s["lng"], s["n"], H.rt(s), H.surl(s)] for s in lst]
    cr_html, cr_ld = H.crumbs([("School rankings", "/schools/"), ("Vancouver", "/schools/vancouver/"), (name, "")])
    body = f"""<section class="sp-sec"><div class="wrap sp">
{cr_html}
<h1>Elementary schools in {html.escape(name)}, Vancouver</h1>
<p class="sp-sub">{H.BASIS}. {H.RATING_NOTE}</p>
<ul class="sp-summary"><li>{len(lst)} elementary school{"s" if len(lst) != 1 else ""} inside {html.escape(name)}: {len(pub)} public, {len(lst) - len(pub)} independent.</li>
{f'<li>Highest-rated public school: <a href="{H.surl(top)}">{html.escape(top["n"])}</a> ({H.rt(top)}/10).</li>' if top else ''}
<li>Your catchment school depends on your exact address, and it can be just outside the neighbourhood. <a href="/schools/#tool">Search your address</a> to see it on the map.</li></ul>
<p class="sr-catch-warn">Catchments change. Confirm with the school district before you register: <a href="{VSB_LOCATOR}" rel="noopener" target="_blank">Vancouver School Board catchment lookup</a>.</p>
{table}
<p><button type="button" class="btn btn-ghost-dark" id="nbMapBtn">Show the map</button></p>
<div id="nbMap" class="sr-map" hidden></div>
<h2>What parents say</h2>
<p>Know one of these schools? Open its page and share a tip for families thinking about it. Tips are read before they appear, and we never name teachers, staff or children.</p>
{H.remind_html("Vancouver")}
<h2>Other Vancouver neighbourhoods</h2>
<p><a href="/blog/best-vancouver-neighbourhoods-elementary-schools/">See all 22 neighbourhoods side by side</a>, with where kindergarten filled up in 2026.</p>
<p class="sp-cities">{" · ".join(f'<a href="/schools/vancouver/{slug(f["properties"]["name"])}/">{html.escape(f["properties"]["name"])}</a>' for f in areas() if f["properties"]["name"] != name)}</p>
<p><small>Neighbourhood boundaries: City of Vancouver local areas, contains information licensed under the Open Government Licence – Vancouver. School results: B.C. Ministry of Education and Child Care FSA open data, Open Government Licence – British Columbia.</small></p>
</div></section>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css" media="print" onload="this.media='all'">
<script>(function(){{var b=document.getElementById('nbMapBtn'),box=document.getElementById('nbMap'),done=false,AREA={json.dumps(feature["geometry"])},PTS={json.dumps(pts)};
b.onclick=function(){{box.hidden=!box.hidden;b.textContent=box.hidden?'Show the map':'Hide the map';if(done||box.hidden)return;done=true;
var sc=document.createElement('script');sc.src='https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js';sc.onload=function(){{
var m=L.map(box,{{scrollWheelZoom:false}});L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}}).addTo(m);setTimeout(function(){{m.invalidateSize()}},300);
var a=L.geoJSON(AREA,{{style:{{color:'#2d2d1f',weight:2,fillColor:'#EEF5C2',fillOpacity:.2}}}});m.fitBounds(a.getBounds(),{{padding:[10,10]}});a.addTo(m);
PTS.forEach(function(p){{L.circleMarker([p[0],p[1]],{{radius:6,weight:1,color:'#fff',fillOpacity:.9,fillColor:p[3]>=8?'#4C6474':p[3]>=6?'#5F7A8B':p[3]>=4?'#9DAFBB':'#C9A227'}}).bindPopup('<a href="'+p[4]+'">'+p[2]+'</a><br>'+p[3]+' out of 10').addTo(m)}});}};document.head.appendChild(sc)}}}})();</script>
"""
    item = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Elementary schools in {name}, Vancouver",
            "itemListElement": [{"@type": "ListItem", "position": i, "url": "https://nurturedbyaanchal.com" + H.surl(s), "name": s["n"]} for i, s in enumerate(lst, 1)]}
    title = f"Elementary schools in {name}, Vancouver ({H.NEXT})"
    desc = H.md(f"{len(lst)} elementary schools in {name}, Vancouver, with ratings from three years of FSA results, before and after school care and a map.")
    return title, desc, cr_ld + f'<script type="application/ld+json">{json.dumps(item)}</script>\n', body
