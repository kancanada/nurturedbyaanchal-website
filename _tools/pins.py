"""Pinterest pin images (1000 x 1500) for blog posts.

    python3 _tools/pins.py            # (re)builds images/pins/blog-<slug>.jpg for every post

Each pin = one of Aanchal's approved posed photos (face-safe crop from focal.json) on top,
the post title on a cream panel below, and the site name. Real photos only, never AI images.
PIN_PHOTO picks the photo per post; posts not listed rotate through APPROVED so neighbouring
pins don't repeat.
"""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_tools"))
from content import POSTS  # noqa: E402

W, H, PHOTO_H = 1000, 1500, 960
CREAM, INK, OLIVE = (251, 248, 240), (34, 34, 26), (102, 102, 64)
FONT_DIR = "/usr/share/fonts/truetype/google-fonts"
APPROVED = ["/images/aanchal-hero.jpg", "/images/album/cozy-sweater.jpg", "/images/aanchal-kitchen.jpg",
            "/images/album/couple-mountains.jpg", "/images/album/lunch.jpg", "/images/album/eat-coconut.jpg",
            "/images/album/family-festive.jpg"]  # maternity/newborn photos only via PIN_PHOTO for those topics
# topic-matched photos; anything not here rotates through APPROVED
PIN_PHOTO = {
    "kiara-advani-postpartum-identity-shift": "/images/album/maternity-white.jpg",
    "our-mothers-fought-for-stability-we-fought-for-identity": "/images/album/maternity-profile.jpg",
    "raising-a-child-starts-with-working-on-yourself": "/images/album/newborn-forest.jpg",
    "successful-women-marriage-sandeep-das": "/images/album/couple-mountains.jpg",
    "i-stopped-trying-to-do-it-all-starting-with-the-cleaning": "/images/album/family-festive.jpg",
    "motherhood-trap-palki-sharma-working-moms": "/images/album/newborn-forest.jpg",
    "touched-out-moms-mental-load-at-night": "/images/album/maternity-teal.jpg",
    "vegetarian-indian-dinners-kids-enjoy-week-plan": "/images/aanchal-kitchen.jpg",
    "year-end-reflection-how-far-youve-come": "/images/aanchal-hero.jpg",
}
FOCAL = json.load(open(os.path.join(ROOT, "_tools", "focal.json")))

def crop_cover(path, w, h):
    im = Image.open(os.path.join(ROOT, path.lstrip("/"))).convert("RGB")
    fx, fy = (float(v.rstrip("%")) / 100 for v in FOCAL.get(path, "50% 30%").split())
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left = min(max(0, round((im.width - w) * fx)), im.width - w)
    top = min(max(0, round((im.height - h) * fy)), im.height - h)
    return im.crop((left, top, left + w, top + h))

def fit_title(draw, title):
    for size in (74, 66, 60, 54, 48):
        font = ImageFont.truetype(f"{FONT_DIR}/Poppins-Bold.ttf", size)
        lines = textwrap.wrap(title, width=max(10, int(840 / (size * 0.56))))
        if len(lines) <= 4 and all(draw.textlength(l, font=font) <= 860 for l in lines):
            return font, lines
    return font, lines[:4]

def make(post, photo):
    canvas = Image.new("RGB", (W, H), CREAM)
    canvas.paste(crop_cover(photo, W, PHOTO_H), (0, 0))
    d = ImageDraw.Draw(canvas)
    title = post["title"].replace("’", "'")
    font, lines = fit_title(d, title)
    lh = int(font.size * 1.18)
    block = lh * len(lines)
    y = PHOTO_H + (H - PHOTO_H - 90 - block) // 2
    for l in lines:
        d.text(((W - d.textlength(l, font=font)) / 2, y), l, font=font, fill=INK)
        y += lh
    small = ImageFont.truetype(f"{FONT_DIR}/Poppins-Medium.ttf", 30)
    s = "nurturedbyaanchal.com"
    d.text(((W - d.textlength(s, font=small)) / 2, H - 78), s, font=small, fill=OLIVE)
    out = os.path.join(ROOT, "images", "pins", f"blog-{post['slug']}.jpg")
    canvas.save(out, quality=86, optimize=True, progressive=True)
    return out

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "images", "pins"), exist_ok=True)
    rot, prev, nxt = 0, None, None
    for i, p in enumerate(POSTS):
        nxt = PIN_PHOTO.get(POSTS[i + 1]["slug"]) if i + 1 < len(POSTS) else None
        photo = PIN_PHOTO.get(p["slug"])
        while not photo or photo in (prev, nxt) and p["slug"] not in PIN_PHOTO:
            photo = APPROVED[rot % len(APPROVED)]
            rot += 1
        prev = photo
        print(make(p, photo).replace(ROOT, ""))
