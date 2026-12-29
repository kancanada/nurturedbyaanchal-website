"""Makes our own small copies of the photos /news/ shows (images/hub/<slug>.jpg), so the page doesn't wait on Wikimedia.
Run it after adding a story and before build.py:  python3 _tools/hub_thumbs.py
It only fetches photos it doesn't have yet. If one fails, /news/ uses the original address, so nothing breaks. (Dec 29, 2026)"""
import io, os, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from PIL import Image, ImageOps
from news import NEWS

OUT = os.path.join(os.path.dirname(HERE), "images", "hub")
KEEP = 40          # newest stories to cover
HOSTS = ("https://commons.wikimedia.org/", "https://images.unsplash.com/")   # freely licensed photos only

os.makedirs(OUT, exist_ok=True)
for n in sorted(NEWS, key=lambda n: n.get("published") or n["date"], reverse=True)[:KEEP]:
    dst, src = os.path.join(OUT, n["slug"] + ".jpg"), n.get("image") or ""
    if os.path.exists(dst) or "thumb" in n or "recall" in n["slug"] or n.get("topic") == "Recalls":
        continue
    try:
        if src.startswith("/images/"):
            raw = open(os.path.join(os.path.dirname(HERE), src.lstrip("/")), "rb").read()
        elif src.startswith(HOSTS):
            req = urllib.request.Request(src.replace("?width=1200", "?width=960").replace("?width=1600", "?width=960"),
                                         headers={"User-Agent": "NurturedByAanchal/1.0 (https://nurturedbyaanchal.com)"})
            raw = urllib.request.urlopen(req, timeout=40).read()
            time.sleep(4)
        else:
            continue
        im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert("RGB")
        im.thumbnail((900, 900))
        im.save(dst, quality=80, optimize=True, progressive=True)
        print("made", n["slug"], im.size, os.path.getsize(dst) // 1024, "KB")
    except Exception as e:
        print("skipped", n["slug"], e)
