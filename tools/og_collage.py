# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Build a 1200x630 link-preview (og:image) collage: four photos in a 2x2 grid,
with the lotus logo and the Sundarakala wordmark in the centre.

    uv run tools/og_collage.py OUT.jpg PHOTO1 PHOTO2 PHOTO3 PHOTO4

Photos go top-left, top-right, bottom-left, bottom-right and are centre-cropped.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1200, 630
GUTTER = 6
CREAM = (251, 246, 238)
CARD = (253, 250, 243)
INK = (26, 19, 16)
RED = (192, 10, 13)
ROOT = Path(__file__).resolve().parent.parent
SS = 3  # supersampling for smooth circle/pill edges


def wordmark_font(size):
    for name in ("assets/autography-wordmark.woff2", "assets/Autography.otf"):
        try:
            return ImageFont.truetype(str(ROOT / name), size)
        except OSError:
            continue
    sys.exit("Could not load the Autography wordmark font")


def main(out, photos):
    canvas = Image.new("RGB", (W, H), CREAM)
    tw, th = (W - GUTTER) // 2, (H - GUTTER) // 2
    for i, p in enumerate(photos):
        tile = ImageOps.fit(Image.open(p).convert("RGB"), (tw, th), Image.LANCZOS)
        x = (i % 2) * (tw + GUTTER)
        y = (i // 2) * (th + GUTTER)
        canvas.paste(tile, (x, y))

    # Overlay drawn at SS x and scaled down for anti-aliased shapes.
    ov = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    cx, cy = W * SS // 2, H * SS // 2 - 34 * SS
    r = 118 * SS
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CARD, outline=INK, width=3 * SS)

    font = wordmark_font(64 * SS)
    text = "Sundarakala"
    l, t, rr, b = d.textbbox((0, 0), text, font=font)
    tw_, th_ = rr - l, b - t
    px, py = 34 * SS, 16 * SS
    top = cy + r - 18 * SS
    box = (cx - tw_ // 2 - px, top, cx + tw_ // 2 + px, top + th_ + 2 * py)
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=CARD, outline=INK, width=3 * SS)
    d.text((cx - tw_ // 2 - l, top + py - t), text, font=font, fill=RED)

    ov = ov.resize((W, H), Image.LANCZOS)
    canvas.paste(ov, (0, 0), ov)

    logo = Image.open(ROOT / "assets/logo.png").convert("RGBA")
    ls = 190
    logo = logo.resize((ls, ls), Image.LANCZOS)
    canvas.paste(logo, (W // 2 - ls // 2, cy // SS - ls // 2), logo)

    canvas.save(out, quality=86, optimize=True, progressive=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2:])
