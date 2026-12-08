"""Capture the illustrated hero screens for preview.

Requires Python Playwright + Pillow:
    python tool/capture_hero_illustrated.py

Renders `tool/hero_illustrated.html` at 2x and saves:
- `slug.webp` (540x960, quality 92)
- `slug@2x.webp` (1080x1920, quality 90)
- `slug.jpg` (540x960, quality 90, fallback)

The hero serves the WebP pair with a JPEG fallback and `decoding="sync"` so the
rotated frames never flash black.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "tool" / "hero_illustrated.html").read_text(encoding="utf-8")
OUT = ROOT / "public" / "apps" / "hero-illustrated"
SCREENS = ("business", "games", "wellbeing")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(
            viewport={"width": 1800, "height": 1040},
            device_scale_factor=2,
        )
        page.set_content(HTML, wait_until="load")
        page.wait_for_timeout(250)

        for slug in SCREENS:
            source = OUT / f"{slug}-2x.png"
            page.locator(f"#{slug}").screenshot(path=str(source))

            image = Image.open(source).convert("RGB")
            retina = OUT / f"{slug}@2x.webp"
            image.save(retina, "WEBP", quality=90, method=6)

            image = image.resize((540, 960), Image.Resampling.LANCZOS)
            webp = OUT / f"{slug}.webp"
            image.save(webp, "WEBP", quality=92, method=6)

            fallback = OUT / f"{slug}.jpg"
            image.save(fallback, "JPEG", quality=90, optimize=True, progressive=True)
            source.unlink()
            print(
                f"{webp.relative_to(ROOT)}  {webp.stat().st_size:,} bytes · "
                f"{retina.relative_to(ROOT)}  {retina.stat().st_size:,} bytes · "
                f"{fallback.relative_to(ROOT)}  {fallback.stat().st_size:,} bytes"
            )

        browser.close()


if __name__ == "__main__":
    main()
