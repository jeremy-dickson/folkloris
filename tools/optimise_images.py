"""Make the web-sized images in assets/images/ from reference/images-original/.

Every output is re-encoded from pixels only, so camera EXIF (including the GPS
position in the Laufwerk photo) is never copied. Each photo gets a JPEG and a
WebP at 1x and 2x of its displayed size on the original Wix desktop layout.

Run from the repo root:  ../.venv/bin/python tools/optimise_images.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "reference" / "images-original"
OUT = ROOT / "assets" / "images"
OUT.mkdir(parents=True, exist_ok=True)

# name: (source file, crop box or None, target aspect or None, widths)
PHOTOS = {
    # Wix showed the crop x 0, y 60, w 5555, h 3255 of the 6016x4016 original
    "band-laufwerk-2024": ("1f1eb5_559b06a6ed5e48c5be8ff507283f9ed0~mv2.jpg", (0, 60, 5555, 3315), None, [800, 1600]),
    "band-foyer-2025": ("581a82_9d23669eab1b49e78d29cb22dae7434a~mv2.jpg", None, 742 / 500, [760, 1500]),
    "video-ugros": ("581a82_ff9d27a6b3cb4c13b3e6b351eb844e67f000.jpg", None, None, [480, 960]),
    "video-in-hell": ("581a82_ed91bb69a2d540de830ce50350b2b9c7f000.jpg", None, None, [480, 960]),
}
# Redrawn logo supplied by Jeremy (Dec 2026). assets/images/logo.svg is a
# hand-cleaned copy of folkloris-logo.svg; the PNG feeds the favicons.
LOGO = "folkloris-logo-transparent.png"
AUDIO_COVER = "f9a47e_e7631916c7e4468091c47929b7acdf8a~mv2.png"


def centre_crop(im: Image.Image, aspect: float) -> Image.Image:
    w, h = im.size
    if w / h > aspect:
        nw = round(h * aspect)
        return im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = round(w / aspect)
    return im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))


def fresh(im: Image.Image) -> Image.Image:
    """Copy pixels into a new image so no metadata survives."""
    out = Image.new(im.mode, im.size)
    out.paste(im)
    return out


def save_pair(im: Image.Image, stem: str) -> None:
    rgb = fresh(im.convert("RGB"))
    rgb.save(OUT / f"{stem}.jpg", "JPEG", quality=80, optimize=True, progressive=True)
    rgb.save(OUT / f"{stem}.webp", "WEBP", quality=78, method=6)


def main() -> None:
    for name, (src, box, aspect, widths) in PHOTOS.items():
        im = Image.open(SRC / src)
        if box:
            im = im.crop(box)
        if aspect:
            im = centre_crop(im, aspect)
        for w in widths:
            h = round(im.height * w / im.width)
            save_pair(im.resize((w, h), Image.LANCZOS), f"{name}-{w}")

    # Social preview: 1200x630 from the hero photo
    hero = Image.open(SRC / PHOTOS["band-laufwerk-2024"][0]).crop(PHOTOS["band-laufwerk-2024"][1])
    og = centre_crop(hero, 1200 / 630).resize((1200, 630), Image.LANCZOS)
    fresh(og.convert("RGB")).save(OUT / "og-image.jpg", "JPEG", quality=82, optimize=True, progressive=True)

    # Audio cover art, shown at 70x70
    cover = fresh(Image.open(SRC / AUDIO_COVER).convert("RGB").resize((140, 140), Image.LANCZOS))
    cover.save(OUT / "audio-cover.jpg", "JPEG", quality=85, optimize=True)
    cover.save(OUT / "audio-cover.webp", "WEBP", quality=85, method=6)

    # Favicons from the logo: cropped to the drawing, centred on a white square
    logo = Image.open(SRC / LOGO).convert("RGBA")
    logo = logo.crop(logo.getchannel("A").getbbox())
    side = round(max(logo.size) * 1.08)
    white = Image.new("RGBA", (side, side), "white")
    white.alpha_composite(logo, ((side - logo.width) // 2, (side - logo.height) // 2))
    white = fresh(white.convert("RGB"))
    white.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png", "PNG", optimize=True)
    white.resize((32, 32), Image.LANCZOS).save(ROOT / "favicon.png", "PNG", optimize=True)
    white.save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    for f in sorted(OUT.iterdir()):
        print(f"{f.stat().st_size // 1024:5d} KB  {f.name}")


if __name__ == "__main__":
    main()
