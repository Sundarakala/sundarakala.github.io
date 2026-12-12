# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["rembg[cpu]", "pillow", "numpy"]
# ///
"""Turn raw tote photos into the shop images used on totes.html.

Removes the background (BiRefNet via rembg), lightly corrects colour, centres
the tote on a 4:5 canvas tinted with a pale wash of its strap colour, adds a
soft shadow, and writes:

    assets/totes/shop/<slug>.jpg       1200x1500 (lightbox / retina)
    assets/totes/shop/<slug>-640.jpg   640x800   (card)

The slug is <design>-<bag>-<strap>, e.g. kali-navy-mustard: bag is cream or
navy, strap one of the colours in STRAPS below (add a new one there, and a
matching .swatch rule in totes.html). For each photo it prints a ready-to-paste
swatch <button> for that design's card in totes.html.

Usage (from the repo root):

    uv run tools/tote_photos.py PHOTO SLUG [PHOTO SLUG ...]
    uv run tools/tote_photos.py --batch FILE     # FILE: one "PHOTO<TAB>SLUG" per line

The first run downloads the BiRefNet model (~1 GB) into ~/.u2net/.
"""
import html
import os
import sys

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "totes", "shop")
W, H = 1200, 1500
BAGS = {"cream": "Cream", "navy": "Navy"}
# Strap colour (RGB) used for the backdrop tint. None = take it from the photo.
STRAPS = {
    "green": (20, 140, 95), "blue": (30, 80, 190), "pink": (205, 35, 105), "red": (195, 25, 40),
    "mustard": (215, 165, 45), "black": (90, 80, 72), "grey": (110, 108, 112), "mauve": (150, 110, 145),
}


def cut_out(path, session):
    from rembg import remove
    im = ImageOps.exif_transpose(Image.open(path))
    im.thumbnail((2000, 2000), Image.LANCZOS)  # phone photos are 3000x4000: plenty, and much faster
    return remove(im, session=session, post_process_mask=True).convert("RGBA")


def enhance(im):
    rgb, a = im.convert("RGB"), im.getchannel("A")
    rgb = ImageOps.autocontrast(rgb, cutoff=0.5, preserve_tone=True)
    rgb = ImageEnhance.Brightness(rgb).enhance(1.05)
    rgb = ImageEnhance.Color(rgb).enhance(1.08)
    rgb = ImageEnhance.Sharpness(rgb).enhance(1.15)
    rgb.putalpha(a)
    return rgb


def fit(im, frac=0.84):
    a = im.getchannel("A").point(lambda v: 0 if v < 12 else v)  # drop faint fringe
    im.putalpha(a)
    im = im.crop(a.getbbox())
    s = min(W * frac / im.width, H * frac / im.height)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def strap_tint(im, strap=None):
    """Pale backdrop colour: the strap colour washed into cream."""
    if STRAPS.get(strap):
        c = np.array(STRAPS[strap], float)
    else:  # most saturated pixels in the top quarter (the straps)
        arr = np.array(im)
        top = arr[: arr.shape[0] // 4]
        px = top[top[..., 3] > 200][:, :3].astype(float)
        sat = px.max(1) - px.min(1)
        c = np.median(px[sat > np.percentile(sat, 70)], 0)
    return tuple(int(v) for v in (c * 0.14 + np.array([250, 246, 240]) * 0.86))


def compose(im, strap=None):
    bg = Image.new("RGBA", (W, H), strap_tint(im, strap) + (255,))
    x, y = (W - im.width) // 2, (H - im.height) // 2
    a = im.getchannel("A")
    for dy, blur, op in [(6, 6, 0.18), (22, 28, 0.22)]:  # contact shadow + soft drop shadow
        m = Image.new("L", (W, H), 0)
        m.paste(a, (x, y + dy))
        m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
        layer = Image.new("RGBA", (W, H), (40, 30, 20, 255))
        layer.putalpha(m)
        bg.alpha_composite(layer)
    bg.alpha_composite(im, (x, y))
    return bg.convert("RGB")


def parse(slug):
    *design, bag, strap = slug.split("-")
    if not design or bag not in BAGS or strap not in STRAPS:
        sys.exit(f"bad slug {slug!r}: want <design>-<cream|navy>-<{'|'.join(STRAPS)}>")
    return bag, strap


def swatch(slug):
    bag, strap = parse(slug)
    colour = f"{BAGS[bag]}, {strap} straps"
    return (f'<button type="button" class="swatch {bag} {strap}" data-slug="{slug}" '
            f'data-colour="{html.escape(colour)}" aria-label="{html.escape(colour)}"></button>')


def main(args):
    if args[:1] == ["--batch"] and len(args) == 2:
        args = [x for line in open(args[1]) if line.strip() for x in line.rstrip("\n").split("\t")[:2]]
    if not args or len(args) % 2:
        sys.exit(__doc__)
    pairs = [(args[i], args[i + 1]) for i in range(0, len(args), 2)]
    for _, slug in pairs:
        parse(slug)
    from rembg import new_session
    session = new_session("birefnet-general")
    os.makedirs(OUT_DIR, exist_ok=True)
    for photo, slug in pairs:
        img = compose(fit(enhance(cut_out(photo, session))), parse(slug)[1])
        img.save(os.path.join(OUT_DIR, f"{slug}.jpg"), quality=84, optimize=True, progressive=True)
        img.resize((640, 800), Image.LANCZOS).save(
            os.path.join(OUT_DIR, f"{slug}-640.jpg"), quality=82, optimize=True, progressive=True)
        print(f"wrote {slug}.jpg and {slug}-640.jpg", file=sys.stderr)
        print(swatch(slug))


if __name__ == "__main__":
    main(sys.argv[1:])
