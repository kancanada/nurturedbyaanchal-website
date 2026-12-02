"""Pinterest pin images (1000 x 1500) for news, guides, recipes and picks, made from each page's own photo.

Runs in GitHub Actions (it needs the internet to download photos):
    python3 _tools/pins_remote.py      # makes images/pins/<kind>-<slug>.jpg for any page that doesn't have one yet

Layout matches the blog pins: photo on top, page title on a cream panel, site name. When the photo needs a credit
(Wikimedia Commons, organizer photos), the credit is printed small on the photo so the pin carries it.
"""
import io, os, re, sys, textwrap, urllib.request
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_tools"))
W, H, PHOTO_H = 1000, 1500, 960
CREAM, INK, OLIVE = (251, 248, 240), (34, 34, 26), (102, 102, 64)
FONTS = os.path.join(ROOT, "_tools", "fonts")

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

def fetch(url):
    if url.startswith("/"):
        return Image.open(os.path.join(ROOT, url.lstrip("/"))).convert("RGB")
    url = re.sub(r"width=\d+", "width=1600", url)
    req = urllib.request.Request(url, headers={"User-Agent": "NurturedByAanchalPinBot/1.0 (nurturedbyaanchal.com)"})
    return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")

def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))

def plain(html):
    return re.sub(r"<[^>]+>", "", html or "").replace("&amp;", "&").strip()

def make(kind, slug, title, image, credit):
    out = os.path.join(ROOT, "images", "pins", f"{kind}-{slug}.jpg")
    if os.path.exists(out):
        return None
    c = Image.new("RGB", (W, H), CREAM)
    c.paste(cover(fetch(image), W, PHOTO_H), (0, 0))
    d = ImageDraw.Draw(c)
    cr = plain(credit)
    if cr and "Unsplash" not in cr:
        f = font("Poppins-Medium.ttf", 20)
        tw = d.textlength(cr, font=f)
        d.rectangle([W - tw - 28, PHOTO_H - 40, W, PHOTO_H], fill=(0, 0, 0))
        d.text((W - tw - 14, PHOTO_H - 34), cr, font=f, fill=(235, 235, 235))
    t = title.replace("’", "'")
    for size in (74, 66, 60, 54, 48):
        f = font("Poppins-Bold.ttf", size)
        lines = textwrap.wrap(t, width=max(10, int(840 / (size * 0.56))))
        if len(lines) <= 4 and all(d.textlength(l, font=f) <= 860 for l in lines):
            break
    lines = lines[:4]
    lh = int(f.size * 1.18)
    y = PHOTO_H + (H - PHOTO_H - 90 - lh * len(lines)) // 2
    for l in lines:
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=INK)
        y += lh
    s = font("Poppins-Medium.ttf", 30)
    d.text(((W - d.textlength("nurturedbyaanchal.com", font=s)) / 2, H - 78), "nurturedbyaanchal.com", font=s, fill=OLIVE)
    c.save(out, quality=86, optimize=True, progressive=True)
    return out

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "images", "pins"), exist_ok=True)
    from news import NEWS
    from content import RECIPES
    try:
        from photos import RECIPE_PHOTOS
    except Exception:
        RECIPE_PHOTOS = {}
    jobs = [("news", n["slug"], n["title"], n["image"], n.get("credit", "")) for n in NEWS if n.get("image")]
    for r in RECIPES:
        img = r.get("image") or (RECIPE_PHOTOS.get(r["slug"], "") + "?w=1200" if r["slug"] in RECIPE_PHOTOS else "")
        if img:
            jobs.append(("recipe", r["slug"], r["title"], img, r.get("credit", "")))
    for job in jobs:
        try:
            p = make(*job)
            if p:
                print("made", p.replace(ROOT, ""))
        except Exception as e:
            print("skip", job[1], e)
