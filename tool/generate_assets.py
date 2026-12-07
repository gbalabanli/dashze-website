"""Generate Dashze brand assets and optimize app screenshots.

Run from the repo root:
    python tool/generate_assets.py

Outputs:
    public/logo/dashze-mark.png        512x512 brand mark
    public/logo/dashze-mark-96.png     96x96 mark for JSON-LD / small uses
    public/favicon.png                 64x64 favicon
    public/apple-touch-icon.png        180x180 touch icon
    public/og/dashze-home.png          1200x630 Open Graph image
    public/apps/**/screens/*.jpg       web-optimized screenshots (540x960)

The script is idempotent. Source screenshots are read from the sibling app repos.
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"

AGENTS = Path(__file__).resolve().parents[2]  # .../agents
POSTURE = AGENTS / "PosturePlanApp" / "store" / "play"
FONT_DIR = AGENTS / "PosturePlanApp" / "assets" / "fonts"

VIOLET = (75, 58, 240)
VIOLET_LIGHT = (124, 92, 255)
INK = (11, 15, 26)
MUTED = (91, 98, 112)
PAPER = (251, 251, 248)


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


def rounded_mask(size: int, radius: int) -> Image.Image:
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return mask


def gradient_square(size: int) -> Image.Image:
    """Diagonal violet gradient."""
    image = Image.new("RGB", (size, size))
    pixels = image.load()
    for y in range(size):
        for x in range(size):
            t = (x / size + y / size) / 2
            # ease the gradient slightly
            t = t ** 0.9
            pixels[x, y] = (
                round(VIOLET[0] + (VIOLET_LIGHT[0] - VIOLET[0]) * t),
                round(VIOLET[1] + (VIOLET_LIGHT[1] - VIOLET[1]) * t),
                round(VIOLET[2] + (VIOLET_LIGHT[2] - VIOLET[2]) * t),
            )
    return image


def make_mark(size: int = 1024) -> Image.Image:
    """Rounded-square mark with three rotated white dashes."""
    base = gradient_square(size).convert("RGBA")

    # Dashes on a separate layer so they can be rotated cleanly.
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    unit = size / 36
    bars = [
        (11.0, 10.4, 14.0),
        (11.0, 16.3, 10.0),
        (11.0, 22.2, 6.0),
    ]
    for x, y, width in bars:
        draw.rounded_rectangle(
            (
                x * unit,
                y * unit,
                (x + width) * unit,
                (y + 3.4) * unit,
            ),
            radius=1.7 * unit,
            fill=(255, 255, 255, 255),
        )
    layer = layer.rotate(-18, resample=Image.Resampling.BICUBIC, center=(size / 2, size / 2))
    base.alpha_composite(layer)

    mask = rounded_mask(size, round(size * 0.28))
    output = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    output.paste(base, (0, 0), mask)
    return output


def paste_shadowed(
    canvas: Image.Image,
    icon: Image.Image,
    xy: tuple[int, int],
    size: int,
    angle: float,
    radius_fraction: float = 0.22,
) -> None:
    icon = icon.convert("RGBA").resize((size, size), Image.Resampling.LANCZOS)
    mask = rounded_mask(size, round(size * radius_fraction))
    tile = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    tile.paste(icon, (0, 0), mask)

    shadow = Image.new("RGBA", (size + 80, size + 80), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)
    shadow_draw.rounded_rectangle(
        (40, 40, 40 + size, 40 + size),
        radius=round(size * radius_fraction),
        fill=(11, 15, 26, 60),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))

    rotated_tile = tile.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    rotated_shadow = shadow.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)

    cx = xy[0] + size // 2
    cy = xy[1] + size // 2
    canvas.alpha_composite(
        rotated_shadow,
        (cx - rotated_shadow.width // 2, cy - rotated_shadow.height // 2 + 10),
    )
    canvas.alpha_composite(
        rotated_tile,
        (cx - rotated_tile.width // 2, cy - rotated_tile.height // 2),
    )


def make_og(mark: Image.Image) -> Image.Image:
    width, height = 1200, 630
    canvas = Image.new("RGBA", (width, height), PAPER + (255,))

    # Soft color blobs.
    blobs = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    blob_draw = ImageDraw.Draw(blobs)
    blob_draw.ellipse((720, -220, 1450, 420), fill=(75, 58, 240, 46))
    blob_draw.ellipse((-260, 380, 480, 900), fill=(14, 159, 110, 32))
    blob_draw.ellipse((880, 380, 1350, 780), fill=(240, 90, 36, 26))
    blobs = blobs.filter(ImageFilter.GaussianBlur(110))
    canvas.alpha_composite(blobs)

    draw = ImageDraw.Draw(canvas)

    # Mark + wordmark.
    mark_tile = mark.resize((92, 92), Image.Resampling.LANCZOS)
    canvas.alpha_composite(mark_tile, (78, 62))
    draw.text((190, 78), "dashze", font=font("Inter-ExtraBold.ttf", 58), fill=INK)

    # Headline.
    draw.text((78, 218), "Small apps.", font=font("Inter-ExtraBold.ttf", 74), fill=INK)
    draw.text((78, 300), "Serious craft.", font=font("Inter-ExtraBold.ttf", 74), fill=VIOLET)
    draw.text(
        (82, 410),
        "Apps for work, play, and wellbeing.",
        font=font("Inter-Medium.ttf", 30),
        fill=MUTED,
    )
    draw.text(
        (82, 520),
        "dashze.com",
        font=font("Inter-SemiBold.ttf", 24),
        fill=INK,
    )
    draw.text(
        (232, 523),
        "  ·  Local-first by default",
        font=font("Inter-Regular.ttf", 22),
        fill=MUTED,
    )

    # App icon cluster.
    posture_icon = Image.open(POSTURE / "icon" / "play-icon-512.png").convert("RGBA")
    paste_shadowed(canvas, posture_icon, (810, 160), 200, -9, 0.22)
    paste_shadowed(canvas, mark, (1010, 335), 120, 6, 0.28)

    return canvas.convert("RGB")


def optimize_screens() -> int:
    count = 0
    jobs = [
        # (source, destination, target width)
        (POSTURE / "screenshots" / "en" / "phone-01-today.png", PUBLIC / "apps/posture-plus/screens/01-today.jpg", 540),
        (POSTURE / "screenshots" / "en" / "phone-02-player-playing.png", PUBLIC / "apps/posture-plus/screens/02-player.jpg", 540),
        (POSTURE / "screenshots" / "en" / "phone-03-player-tick.png", PUBLIC / "apps/posture-plus/screens/03-tick.jpg", 540),
        (POSTURE / "screenshots" / "en" / "phone-04-drawer.png", PUBLIC / "apps/posture-plus/screens/04-drawer.jpg", 540),
        (POSTURE / "screenshots" / "en" / "phone-05-progress.png", PUBLIC / "apps/posture-plus/screens/05-progress.jpg", 540),
        (POSTURE / "screenshots" / "en" / "phone-06-preview.png", PUBLIC / "apps/posture-plus/screens/06-preview.jpg", 540),
    ]
    for source, destination, width in jobs:
        if not source.exists():
            raise FileNotFoundError(source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        image = Image.open(source).convert("RGB")
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        image.save(destination, "JPEG", quality=82, optimize=True, progressive=True)
        count += 1
    return count


def main() -> None:
    (PUBLIC / "logo").mkdir(parents=True, exist_ok=True)
    (PUBLIC / "og").mkdir(parents=True, exist_ok=True)

    mark = make_mark(1024)
    mark.resize((512, 512), Image.Resampling.LANCZOS).save(PUBLIC / "logo/dashze-mark.png")
    mark.resize((96, 96), Image.Resampling.LANCZOS).save(PUBLIC / "logo/dashze-mark-96.png")
    mark.resize((180, 180), Image.Resampling.LANCZOS).save(PUBLIC / "apple-touch-icon.png")
    mark.resize((64, 64), Image.Resampling.LANCZOS).save(PUBLIC / "favicon.png")

    og = make_og(mark)
    og.save(PUBLIC / "og/dashze-home.png", "PNG", optimize=True)

    count = optimize_screens()
    print(f"Generated mark, favicon, apple-touch, OG image; optimized {count} screenshots.")


if __name__ == "__main__":
    main()
