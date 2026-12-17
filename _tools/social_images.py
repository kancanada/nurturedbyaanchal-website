"""1200x630 share images for blog posts: the post's own photo with its title on it, in Poppins.
Written to images/social/{slug}-{hash}.jpg; only rebuilt when the title or photo changes."""
import hashlib, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
FONT_SMALL = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
HOLD = {"lunch.jpg", "newborn-forest.jpg", "maternity-white.jpg"}   # photos on hold: never used for sharing
FALLBACK = "images/aanchal-hero.jpg"
W, H = 1200, 630


def _font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def _wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=font) <= width:
            cur = test
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def make(slug, title, photo, focal_y=0.3):
    src = photo.lstrip("/") if photo and photo.startswith("/") else FALLBACK
    if not os.path.exists(src) or os.path.basename(src) in HOLD:
        src = FALLBACK
    key = hashlib.md5(f"{title}|{src}|v2".encode()).hexdigest()[:8]
    out = f"images/social/{slug}-{key}.jpg"
    if os.path.exists(out):
        return "/" + out
    os.makedirs("images/social", exist_ok=True)
    for old in os.listdir("images/social"):
        if old.startswith(slug + "-"):
            os.remove(os.path.join("images/social", old))
    im = Image.open(src).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    top = int(max(0, min(im.height - H, im.height * focal_y - H / 2)))
    left = (im.width - W) // 2
    im = im.crop((left, top, left + W, top + H))
    # dark band on the left for the title
    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for x in range(W):
        sd.line([(x, 0), (x, H)], fill=int(230 * min(1, max(0, 1.25 - x / (W * 0.62)))))
    im = Image.composite(Image.new("RGB", (W, H), (28, 30, 22)), im, shade)
    d = ImageDraw.Draw(im)
    size = 58
    while size > 34:
        f = _font(FONT, size)
        lines = _wrap(d, title, f, 640)
        if len(lines) <= 4:
            break
        size -= 4
    y = (H - len(lines) * size * 1.22) / 2 - 10
    for ln in lines:
        d.text((64, y), ln, font=f, fill=(255, 255, 255))
        y += size * 1.22
    d.text((64, H - 70), "Nurtured by Aanchal", font=_font(FONT_SMALL, 26), fill=(238, 245, 194))
    im.save(out, quality=84)
    return "/" + out
